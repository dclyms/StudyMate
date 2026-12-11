"""StudyMate is a RAG-based study assistant for lecture notes but I used only some of them since
a big chunk was images etc. (SEN4029 term project)."""

import csv
import os
import sys
import time

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHAT_MODELS = ["gemini-flash-lite-latest", "gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-flash-latest"]
# next one is used when the daily limit is hit
EMBED_MODEL = "gemini-embedding-001"
DOCS_DIR = "docs"
INDEX_DIR = "faiss_index"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
TOP_K = 4
EMBED_BATCH = 80

DELAY_SECONDS = 7         # free-tier rate limit

QUESTIONS = [
    "What are the five principles of prompting covered in the course?",
    "What is the difference between zero-shot and few-shot prompting?",
    "What is Retrieval-Augmented Generation (RAG) and why is it used?",
    "What is a vector database and what role does it play in RAG?",
    "What are embeddings?",
    "What is LCEL (LangChain Expression Language) and why is it used?",
    "Why is chunking necessary when working with long documents?",
    "What is a hallucination in the context of LLMs?",
    "What is chain-of-thought prompting?",
    # out of scope questions to ask
    "Who won the 2018 FIFA World Cup?",
    "What grade do I need to pass this course?",
]

PROMPT_A = """Answer the following question.

Question: {question}"""

PROMPT_B = """Use the context below to answer the question.

Context:
{context}

Question: {question}"""

PROMPT_C = """You are a teaching assistant for a university course on Prompt Engineering and Generative AI.
Your job is to answer student questions using ONLY the lecture material provided below.

Rules:
1. Use only information found in the context. Do not use outside knowledge.
2. If the context does not contain the answer, reply exactly: "This is not covered in the lecture material."
3. Think step by step: first identify which parts of the context are relevant, then write the answer.
4. Cite the source file and page for every claim, like [lecture2.pdf, p.5].

Context:
{context}

Question: {question}

Respond in this format:
Relevant parts: <one or two sentences naming the relevant context>
Answer: <a clear answer in 2-5 sentences, with citations>"""

STRATEGIES = [
    ("A_no_rag", PROMPT_A, False),
    ("B_basic_rag", PROMPT_B, True),
    ("C_engineered_rag", PROMPT_C, True),
]


def build_or_load_index(embeddings):
    if os.path.isdir(INDEX_DIR):
        print(f"Loading existing index from {INDEX_DIR}/ (delete it to rebuild)")
        return FAISS.load_local(INDEX_DIR, embeddings, allow_dangerous_deserialization=True)

    pdfs = sorted(f for f in os.listdir(DOCS_DIR) if f.lower().endswith(".pdf"))
    if not pdfs:
        sys.exit(f"No PDFs found in {DOCS_DIR}/. Add your lecture PDFs and run again.")

    pages = []
    for name in pdfs:
        loaded = PyPDFLoader(os.path.join(DOCS_DIR, name)).load()
        for p in loaded:
            p.metadata["source_file"] = name
        pages.extend(loaded)
        print(f"Loaded {name}: {len(loaded)} pages")

    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(pages)
    print(f"Split into {len(chunks)} chunks. Embedding...")

    index = None
    for i in range(0, len(chunks), EMBED_BATCH):
        batch = chunks[i:i + EMBED_BATCH]
        print(f"Embedding chunks {i + 1}-{i + len(batch)} of {len(chunks)}")
        for attempt in range(3):
            try:
                if index is None:
                    index = FAISS.from_documents(batch, embeddings)
                else:
                    index.add_documents(batch)
                break
            except Exception as e:
                print(f"  Rate limited, waiting 65s... ({str(e)[:80]})")
                time.sleep(65)
        else:
            sys.exit("Embedding failed. Wait a minute and run again.")
        if i + EMBED_BATCH < len(chunks):
            time.sleep(65)
    index.save_local(INDEX_DIR)
    print(f"Index saved to {INDEX_DIR}/")
    return index


def format_context(docs):
    parts = []
    for d in docs:
        page = d.metadata.get("page", 0) + 1
        parts.append(f"[{d.metadata.get('source_file', '?')}, p.{page}]\n{d.page_content}")
    return "\n\n---\n\n".join(parts)


FIELDS = ["q_id", "question", "strategy", "model", "answer", "retrieved_sources",
          "correct (Y/P/N)", "hallucination (Y/N)", "cited correctly (Y/N/-)", "notes"]


class DailyLimit(Exception):
    pass


def ask(llm, prompt, retries=3):
    for attempt in range(retries):
        try:
            content = llm.invoke(prompt).content
            if isinstance(content, list):
                content = "".join(c.get("text", "") if isinstance(c, dict) else str(c) for c in content)
            return content.strip()
        except Exception as e:
            msg = str(e)
            if "PerDay" in msg or "per day" in msg or "NOT_FOUND" in msg or "404" in msg:
                raise DailyLimit()
            wait = 30 * (attempt + 1)
            print(f"  Error: {msg[:150]}\n  Retrying in {wait}s...")
            time.sleep(wait)
    return "ERROR: no response after retries"


def load_done():
    if not os.path.exists("results.csv"):
        return []
    with open("results.csv", encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if not r["answer"].startswith("ERROR")]
    ids = {q: f"Q{i}" for i, q in enumerate(QUESTIONS, 1)}
    rows = [r for r in rows if r["question"] in ids]
    for r in rows:
        r["model"] = r.get("model") or "gemini-flash-latest"
        r["q_id"] = ids[r["question"]]
    return rows


def save(rows):
    with open("results.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    with open("results.md", "w", encoding="utf-8") as f:
        f.write(f"# Results\n\nEmbeddings: {EMBED_MODEL} | top_k={TOP_K}\n\n")
        for r in rows:
            f.write(f"## {r['q_id']} - {r['strategy']} ({r['model']})\n\n**Question:** {r['question']}\n\n")
            if r["retrieved_sources"]:
                f.write(f"**Retrieved:** {r['retrieved_sources']}\n\n")
            f.write(f"**Answer:**\n\n{r['answer']}\n\n---\n\n")


def main():
    load_dotenv()
    if not os.getenv("GOOGLE_API_KEY"):
        sys.exit("GOOGLE_API_KEY not set. Put it in a .env file next to this script.")

    embeddings = GoogleGenerativeAIEmbeddings(model=EMBED_MODEL)
    index = build_or_load_index(embeddings)

    rows = load_done()
    done = {(r["question"], r["strategy"]) for r in rows}
    if done:
        print(f"Resuming: {len(done)} answers already in results.csv")

    model_i = 0
    llm = ChatGoogleGenerativeAI(model=CHAT_MODELS[model_i], temperature=0)
    total = len(QUESTIONS) * len(STRATEGIES)
    n = 0
    for qi, question in enumerate(QUESTIONS, 1):
        docs = index.similarity_search(question, k=TOP_K)
        context = format_context(docs)
        sources = "; ".join(
            f"{d.metadata.get('source_file', '?')} p.{d.metadata.get('page', 0) + 1}" for d in docs
        )
        for name, template, uses_rag in STRATEGIES:
            n += 1
            if (question, name) in done:
                continue
            print(f"[{n}/{total}] Q{qi} - {name} ({CHAT_MODELS[model_i]})")
            prompt = template.format(context=context, question=question)
            while True:
                try:
                    answer = ask(llm, prompt)
                    break
                except DailyLimit:
                    model_i += 1
                    if model_i >= len(CHAT_MODELS):
                        save(rows)
                        sys.exit("Daily limit reached on all models. Progress saved - run again later to continue.")
                    print(f"  Daily limit hit or model unavailable, switching to {CHAT_MODELS[model_i]}")
                    llm = ChatGoogleGenerativeAI(model=CHAT_MODELS[model_i], temperature=0)
            rows.append({
                "q_id": f"Q{qi}", "question": question, "strategy": name,
                "model": CHAT_MODELS[model_i], "answer": answer,
                "retrieved_sources": sources if uses_rag else "",
            })
            rows.sort(key=lambda r: (int(r["q_id"][1:]), r["strategy"]))
            save(rows)
            time.sleep(DELAY_SECONDS)

    print("\nDone. Open results.csv (Excel) to score the answers, results.md to read them.")


if __name__ == "__main__":
    main()
