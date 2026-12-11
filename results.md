# Results

Embeddings: gemini-embedding-001 | top_k=4

## Q1 - A_no_rag (gemini-flash-lite-latest)

**Question:** What are the five principles of prompting covered in the course?

**Answer:**

Based on the widely recognized prompt engineering framework taught by Dr. Jules White (popularized through Vanderbilt University's generative AI courses), the five principles of prompting are:

1. **Give clear and specific instructions:** Clearly state what you want the AI to do, including details, context, and the desired format or constraints.
2. **Provide reference text:** Give the AI source material, data, or text to base its answer on, which helps reduce hallucinations and ensures accuracy.
3. **Split complex tasks into simpler steps (Chaining):** Break down large, complicated requests into smaller, sequential prompts or subtasks to guide the AI more effectively.
4. **Give the model time to "think":** Instruct the model to reason through a problem step-by-step or show its work before giving the final answer (often referred to as Chain-of-Thought prompting).
5. **Use external tools:** Leverage external resources (like code interpreters, calculators, or retrieval-augmented generation) to supplement the AI's capabilities when needed. 

*(Note: If you are referring to a specific proprietary course outside of this standard framework, please provide the course name or context, and I can tailor the answer accordingly!)*

---

## Q1 - B_basic_rag (gemini-flash-lite-latest)

**Question:** What are the five principles of prompting covered in the course?

**Retrieved:** lecture2_five_principals_of_prompt_engineering.pdf p.1; lecture2_five_principals_of_prompt_engineering.pdf p.2; lecture2_five_principals_of_prompt_engineering.pdf p.16; lecture2_five_principals_of_prompt_engineering.pdf p.15

**Answer:**

Based on the provided context, the five principles of prompting are:

1. **Give Direction:** Style, Persona, Context.
2. **Specify Format:** Structure, Rules, Output Type.
3. **Provide Examples:** Few-Shot Learning, Demonstration.
4. **Evaluate Quality:** Measurement, Feedback, Iteration.
5. **Divide Labor:** Task Decomposition, Chaining, Reasoning.

---

## Q1 - C_engineered_rag (gemini-flash-lite-latest)

**Question:** What are the five principles of prompting covered in the course?

**Retrieved:** lecture2_five_principals_of_prompt_engineering.pdf p.1; lecture2_five_principals_of_prompt_engineering.pdf p.2; lecture2_five_principals_of_prompt_engineering.pdf p.16; lecture2_five_principals_of_prompt_engineering.pdf p.15

**Answer:**

Relevant parts: The lecture outlines an overview of the Five Principles of Prompting, which include giving direction, specifying format, providing examples, evaluating quality, and dividing labor.

Answer: The five principles of prompting covered in the course are:
1. Give Direction (Style, Persona, Context) [lecture2_five_principals_of_prompt_engineering.pdf, p.16].
2. Specify Format (Structure, Rules, Output Type) [lecture2_five_principals_of_prompt_engineering.pdf, p.16].
3. Provide Examples (Few-Shot Learning, Demonstration) [lecture2_five_principals_of_prompt_engineering.pdf, p.16].
4. Evaluate Quality (Measurement, Feedback, Iteration) [lecture2_five_principals_of_prompt_engineering.pdf, p.16].
5. Divide Labor (Task Decomposition, Chaining, Reasoning) [lecture2_five_principals_of_prompt_engineering.pdf, p.16].

---

## Q2 - A_no_rag (gemini-flash-latest)

**Question:** What is the difference between zero-shot and few-shot prompting?

**Answer:**

The primary difference between **zero-shot** and **few-shot prompting** lies in whether or not you provide the language model with **examples** of the desired output before asking it to perform a task.

---

### 1. Zero-Shot Prompting
In **zero-shot prompting**, you give the model an instruction or a question **without any examples** of how to solve it. You rely entirely on the model's pre-trained knowledge to understand the task and generate the correct response.

* **Best for:** Simple tasks, common knowledge, standard translations, or general summarization.
* **Pros:** Fast, uses fewer tokens (cheaper and faster processing).
* **Cons:** Less reliable for complex logic, niche tasks, or strict formatting requirements.

> **Example:**
> *Prompt:* 
> "Classify the sentiment of the following sentence as Positive, Neutral, or Negative: 'The battery life is decent, but the screen is too dim.'"
> 
> *Model Output:* 
> "Neutral"

---

### 2. Few-Shot Prompting
In **few-shot prompting**, you provide the model with a **few examples (demonstrations)** of the task being completed before asking it to handle the new input. This is also known as *in-context learning*, as the model learns the desired pattern, tone, or format from the context provided in the prompt itself.

*(Note: If you provide exactly one example, it is often called **one-shot prompting**).*

* **Best for:** Tasks requiring a specific output format (e.g., JSON), complex reasoning, uncommon tasks, or nuanced tone/style matching.
* **Pros:** Significantly improves accuracy and consistency; guides the model to follow strict rules.
* **Cons:** Uses more tokens (more expensive and can hit context window limits).

> **Example:**
> *Prompt:* 
> "Classify the sentiment based on these examples:
> 
> Text: 'The food arrived cold and late.'  
> Sentiment: Negative  
> 
> Text: 'Best purchase I have made all year!'  
> Sentiment: Positive  
> 
> Text: 'The battery life is decent, but the screen is too dim.'  
> Sentiment:"
> 
> *Model Output:* 
> "Negative" (or "Mixed/Neutral", guided by the provided pattern)

---

### Summary Comparison

| Feature | Zero-Shot Prompting | Few-Shot Prompting |
| :--- | :--- | :--- |
| **Examples Provided** | 0 examples | 2 to 5+ examples |
| **Token Usage** | Low (Cheaper) | High (More expensive) |
| **Format Control** | Lower; model decides format | High; model mimics the format of examples |
| **Best Used For** | Direct questions, straightforward tasks | Complex logic, specific schemas, niche tasks |

---

## Q2 - B_basic_rag (gemini-flash-latest)

**Question:** What is the difference between zero-shot and few-shot prompting?

**Retrieved:** L5.pdf p.47; L5.pdf p.48; L4.pdf p.2; L4.pdf p.39

**Answer:**

Based on the provided context ([L5.pdf, p.47]), the differences between zero-shot and few-shot prompting are:

* **Zero-shot:** Provides no examples and relies solely on the prompt instructions to complete the task.
* **Few-shot:** Includes examples of the task directly within the prompt, which often leads to more precise and desirable outputs. 

Additionally, there is a trade-off between the two involving token usage versus output quality and determinism.

---

## Q2 - C_engineered_rag (gemini-flash-latest)

**Question:** What is the difference between zero-shot and few-shot prompting?

**Retrieved:** L5.pdf p.47; L5.pdf p.48; L4.pdf p.2; L4.pdf p.39

**Answer:**

Relevant parts: The relevant section is [L5.pdf, p.47], which defines and contrasts zero-shot and few-shot (k-shot) learning along with their trade-offs.

Answer: Zero-shot prompting provides no examples and relies solely on the instructions given in the prompt [L5.pdf, p.47]. In contrast, few-shot prompting provides examples of the task within the prompt, which often leads to more precise and desirable outputs [L5.pdf, p.47]. Choosing between them involves a trade-off between token usage versus output quality and determinism [L5.pdf, p.47].

---

## Q3 - A_no_rag (gemini-flash-latest)

**Question:** What is Retrieval-Augmented Generation (RAG) and why is it used?

**Answer:**

**Retrieval-Augmented Generation (RAG)** is an artificial intelligence framework that improves the quality and accuracy of Large Language Model (LLM) responses by grounding the model on external, authoritative sources of information before generating an answer.

To use an analogy: A standard LLM operates like a student taking a **closed-book exam** (relying only on what it memorized during training), whereas a RAG system operates like an **open-book exam** (it looks up relevant reference material to answer the question).

---

### How RAG Works
A basic RAG process follows three steps:

1. **Retrieval:** When a user asks a question, the system searches an external knowledge base (such as company documents, PDFs, or a live database) to find the most relevant information or documents related to the query.
2. **Augmentation:** The system combines the user's original question with the retrieved documents into a single, detailed prompt.
3. **Generation:** The LLM reads the combined prompt and generates an accurate, context-aware answer based on the retrieved facts.

---

### Why is RAG Used?
Standard LLMs (like base GPT-4) are powerful, but they have critical limitations. RAG is used to solve these core problems:

#### 1. Prevents "Hallucinations"
LLMs can confidently generate false or fabricated information when they don’t know an answer. RAG strictly anchors the model to provided reference text, drastically reducing hallucinations.

#### 2. Access to Up-to-Date Information
LLMs have a knowledge "cutoff date" and cannot answer questions about recent events unless retrained. RAG connects the LLM to real-time data feeds, recent news, or updated databases without needing to retrain the model.

#### 3. Integration with Private/Proprietary Data
Most organizations cannot train an LLM on their internal data due to cost, privacy, or security concerns. RAG allows businesses to securely connect LLMs to private knowledge bases (e.g., HR policies, financial records, internal wikis) so employees or customers can query them conversationally.

#### 4. Cost-Effective and Efficient
Training or fine-tuning an LLM requires massive computational power, specialized expertise, and significant money. Updating a RAG system simply requires adding, editing, or deleting documents in a database, which is fast and inexpensive.

#### 5. Source Attribution and Auditability
Standard LLMs cannot reliably cite where they learned a piece of information. Because RAG retrieves specific documents to form an answer, it can provide exact citations and sources, allowing users to verify the information.

---

## Q3 - B_basic_rag (gemini-flash-latest)

**Question:** What is Retrieval-Augmented Generation (RAG) and why is it used?

**Retrieved:** L6.pdf p.11; L6.pdf p.12; L6.pdf p.2; L6.pdf p.30

**Answer:**

Based on the provided context:

**What is Retrieval-Augmented Generation (RAG)?**
* It is a pattern that uses vector search (leveraging embeddings and vector databases) to dynamically find and insert the most relevant context into a prompt for a Large Language Model (LLM). 
* Its process involves breaking documents into chunks, indexing those chunks in a vector database, searching by vector for similar records, and inserting those records into the prompt as context.

**Why is it used?**
* **Context window limitations:** It is used when it is impossible to fit an entire history or extensive documents into the LLM's context window.
* **Overcoming keyword search limitations:** It provides a solution when traditional keyword search returns too many irrelevant results, allowing the system to retrieve the most relevant records via vector similarity.
* **Accurate LLM responses:** By injecting the most relevant retrieved records into the prompt, it enables the LLM to have the necessary context to answer user queries correctly.

---

## Q3 - C_engineered_rag (gemini-flash-latest)

**Question:** What is Retrieval-Augmented Generation (RAG) and why is it used?

**Retrieved:** L6.pdf p.11; L6.pdf p.12; L6.pdf p.2; L6.pdf p.30

**Answer:**

Relevant parts: [L6.pdf, p.11] defines RAG and details its process, while [L6.pdf, p.2] and [L6.pdf, p.12] explain how it leverages vector databases to provide relevant context when it is impossible to fit all information into the context window.

Answer: Retrieval-Augmented Generation (RAG) is a pattern that uses vector search, powered by embeddings and vector databases, to dynamically insert the most relevant context into a prompt [L6.pdf, p.2, p.11]. In this process, documents are broken into chunks, indexed in a vector database, searched for similarity, and inserted into the prompt as context [L6.pdf, p.11]. It is used to provide an LLM with relevant context in situations where it is impossible to fit all history or data into the context window and where keyword search yields too many irrelevant results [L6.pdf, p.12].

---

## Q4 - A_no_rag (gemini-flash-latest)

**Question:** What is a vector database and what role does it play in RAG?

**Answer:**

Here is an explanation of what a vector database is and how it functions as the backbone of a Retrieval-Augmented Generation (RAG) system.

---

### 1. What is a Vector Database?

A **vector database** is a specialized database designed to store, index, and query unstructured data (like text, images, audio, or video) represented as **high-dimensional numerical vectors** called **embeddings**.

* **How embeddings work:** Machine learning models (embedding models) read data—such as a sentence—and translate its meaning into a long list of numbers (a vector). Words or concepts with similar meanings are mapped close together in this mathematical space (e.g., "king" and "queen" will be closer to each other than "king" and "refrigerator").
* **How it searches:** Traditional databases search for exact matches (e.g., SQL queries like `WHERE title = 'apple'`). A vector database searches by **semantic similarity** using metrics like *Cosine Similarity* or *Euclidean Distance*. It finds the "nearest neighbors"—the data points that mean roughly the same thing as the query, even if they don't share identical keywords.

Common vector databases include **Pinecone, Weaviate, Milvus, Qdrant, and Chroma**, as well as extensions to traditional databases like **pgvector** for PostgreSQL.

---

### 2. What Role Does it Play in RAG?

**RAG (Retrieval-Augmented Generation)** is an AI framework that connects a Large Language Model (LLM) to an external knowledge source. This allows the LLM to access proprietary, private, or real-time data without needing to be retrained, while significantly reducing "hallucinations."

In a RAG pipeline, the vector database serves as the **memory and retrieval engine** (the "R" in RAG). 

Here is its role, broken down by the workflow:

#### A. The Ingestion Phase (Building the Library)
1. **Chunking:** A company's internal documents (PDFs, Notion pages, customer support logs) are broken into smaller text chunks.
2. **Embedding:** An embedding model converts each chunk into a mathematical vector.
3. **Storage:** The vector database stores these vectors alongside metadata (the actual text, source URL, timestamps, etc.) and creates an index optimized for rapid searching.

#### B. The Query Phase (Finding the Right Information)
1. **User asks a question:** For example, *"What is our refund policy for broken items?"*
2. **Query converted to a vector:** The question is converted into an embedding using the same model.
3. **Vector Database Retrieval:** The vector database performs an **Approximate Nearest Neighbor (ANN)** search to instantly locate the chunks of text whose vector representations are mathematically closest to the question's vector.
   * *Key Benefit:* Even if the document says *"Returning damaged goods"* instead of *"refund policy for broken items,"* the vector database finds it because it matches by **meaning**, not keywords.

#### C. The Generation Phase (Augmenting the LLM)
1. The vector database returns the top most relevant chunks (e.g., the top 3 passages).
2. The system inserts these passages into a prompt alongside the original question: 
   > *"Context: [Retrieved text from vector DB]. Question: What is our refund policy for broken items? Please answer based strictly on the context."*
3. The LLM reads the context and generates an accurate, grounded answer.

---

### Summary: Why the Vector Database is Crucial to RAG

Without a vector database, an LLM in a RAG system would either:
* **Fail to find the right data:** Keyword searches miss synonyms, misspellings, and conceptual matches.
* **Be too slow and expensive:** You cannot feed an entire library of documents into the LLM's prompt window for every query. 

The vector database acts as the **efficient filter**, scanning millions of documents in milliseconds to pull out only the specific paragraphs the LLM needs to answer the user's prompt accurately.

---

## Q4 - B_basic_rag (gemini-flash-latest)

**Question:** What is a vector database and what role does it play in RAG?

**Retrieved:** L6.pdf p.3; L6.pdf p.11; L6.pdf p.12; L6.pdf p.2

**Answer:**

Based on the provided context:

**What is a Vector Database?**
A vector database is a tool for storing text data that enables querying based on semantic similarity or meaning. Its primary use case in LLMs is to decrease hallucinations by referencing external data, thereby improving response accuracy and quality. 

**Role in Retrieval-Augmented Generation (RAG):**
A vector database powers RAG by:
1. **Indexing Data:** Storing and indexing document chunks.
2. **Vector Searching:** Performing vector searches using a query to find the most relevant or similar records (semantic search).
3. **Supplying Context:** Allowing those retrieved records to be dynamically inserted/injected into the prompt as context for the LLM to generate an accurate response.

---

## Q4 - C_engineered_rag (gemini-flash-latest)

**Question:** What is a vector database and what role does it play in RAG?

**Retrieved:** L6.pdf p.3; L6.pdf p.11; L6.pdf p.12; L6.pdf p.2

**Answer:**

Relevant parts: The definition and use cases of a vector database are found in [L6.pdf, p.3], while its role in Retrieval-Augmented Generation (RAG) is detailed in [L6.pdf, p.2] and [L6.pdf, p.11].

Answer: A vector database is a tool for storing text data that enables querying based on semantic similarity or meaning [L6.pdf, p.3]. In Retrieval-Augmented Generation (RAG), it is used to index document chunks and search by vector for similar records to dynamically insert the most relevant context into a prompt [L6.pdf, p.11]. By providing this external context, the vector database powers RAG to decrease hallucinations and improve response accuracy and quality [L6.pdf, p.2, p.3].

---

## Q5 - A_no_rag (gemini-flash-latest)

**Question:** What are embeddings?

**Answer:**

In machine learning and artificial intelligence, an **embedding** is a way of translating real-world concepts (like words, images, audio, or user profiles) into a **list of numbers (a vector)** that a computer can understand. 

Crucially, embeddings are designed so that **things with similar meanings are placed close together** in mathematical space.

Here is a breakdown of how they work, why they matter, and how they are used:

---

### 1. The Core Idea: Mapping Meaning to Numbers
Computers cannot understand the concept of a "dog" or the feeling of a "happy" song—they only understand numbers.

An embedding algorithm analyzes data and assigns it coordinates in a multi-dimensional space (often hundreds or thousands of dimensions). 

* **Simple 2D Analogy:** Imagine placing animals on a 2D grid based on two traits: *Size* (X-axis) and *Furriness* (Y-axis).
  * A **cat** and a **dog** would be very close to each other (similar size, high furriness).
  * An **alligator** would be far away (larger, zero furriness).
* In real AI models, instead of just 2 traits, embeddings use **hundreds of hidden dimensions** to capture complex, subtle nuances of meaning.

---

### 2. Why Not Just Use Simple Numbers?
Before modern embeddings, a common approach was **One-Hot Encoding**, where every word was given a unique ID (e.g., Cat = `[1, 0, 0]`, Dog = `[0, 1, 0]`, Airplane = `[0, 0, 1]`). 

The problem? To the computer, the mathematical difference between "cat" and "dog" was the exact same as the difference between "cat" and "airplane." It captured **identity**, but zero **meaning**.

Embeddings solve this by creating **dense vectors**:
* **Cat:** `[0.2, -0.4, 0.9, ...]`
* **Kitten:** `[0.2, -0.3, 0.8, ...]` *(very close to Cat)*
* **Rocket:** `[-0.8, 0.7, -0.1, ...]` *(very far from Cat)*

---

### 3. The "Magic" of Embeddings: Concept Math
Because embeddings represent meaning geometrically, you can actually perform math on concepts. 

The most famous example is from word embeddings (like Word2Vec):
> **Vector("King") - Vector("Man") + Vector("Woman") ≈ Vector("Queen")**

If you take the concept of a King, subtract the "maleness," and add the "femaleness," the resulting coordinates land extremely close to the word "Queen."

---

### 4. Common Types of Embeddings
Embeddings aren't just for text:
* **Text/Word Embeddings:** (e.g., Word2Vec, BERT, OpenAI text-embedding-3) Used to understand sentences, documents, and queries.
* **Image Embeddings:** (e.g., CLIP) Convert pictures into vectors. Similar images (e.g., two different pictures of sunsets) will have similar vectors.
* **User/Item Embeddings:** Used by Spotify or Netflix. If two users like similar movies, their user embeddings will be close together, allowing the algorithm to recommend new movies to one based on the other.

---

### 5. Where Are They Used Today?
1. **Semantic Search:** Searching for *"inexpensive places to stay"* will successfully return results containing *"cheap hotels"*, even though they share no common words, because their embeddings are close.
2. **Recommendation Systems:** Powering the "You might also like..." sections on Amazon, YouTube, and TikTok.
3. **Retrieval-Augmented Generation (RAG):** Modern AI chatbots (like ChatGPT) use embeddings to search through thousands of internal company documents to find the exact paragraph needed to answer your question.
4. **Fraud Detection:** Identifying unusual patterns of credit card transactions by finding transactions that drift far away from a user's typical "embedding."

---

## Q5 - B_basic_rag (gemini-flash-latest)

**Question:** What are embeddings?

**Retrieved:** L6.pdf p.5; L6.pdf p.14; L6.pdf p.18; L6.pdf p.4

**Answer:**

Based on the context, **embeddings** are the vector representations of text returned from a pretrained AI model. 

Key details include:
* **Vectors / Coordinates:** They are lists of numbers that act as coordinates in a multi-dimensional "latent space" (for example, OpenAI's `text-embedding-ada-002` creates a vector of 1,536 numbers).
* **Semantic Meaning:** During training, models learn to position text in this space so that texts that appear together (or share semantic meaning) are placed closer together, while unrelated texts are pushed further apart.
* **Consistency:** The same text will always yield the same vector when using the same model.

---

## Q5 - C_engineered_rag (gemini-flash-latest)

**Question:** What are embeddings?

**Retrieved:** L6.pdf p.5; L6.pdf p.14; L6.pdf p.18; L6.pdf p.4

**Answer:**

Relevant parts: The definition of embeddings is introduced in [L6.pdf, p.14], with further explanation of vectors and how embeddings function in latent space provided in [L6.pdf, p.4] and [L6.pdf, p.5].

Answer: Embeddings are the vector representations of text returned from a pretrained AI model [L6.pdf, p.14]. These vectors are lists of numbers that serve as coordinates representing text or images in a multi-dimensional space [L6.pdf, p.4]. During model training, text is positioned in this "latent space" such that texts appearing together are pushed closer to one another, while unrelated texts are pushed further apart [L6.pdf, p.5].

---

## Q6 - A_no_rag (gemini-flash-latest)

**Question:** What is LCEL (LangChain Expression Language) and why is it used?

**Answer:**

**LCEL (LangChain Expression Language)** is a declarative orchestration syntax introduced by LangChain to easily compose and chain together different components (such as prompts, models, output parsers, and custom functions). 

It uses the Unix-style pipe operator (`|`) to pass the output of one step as the input to the next step, providing a unified, production-ready interface for building LLM-powered applications.

---

### What does it look like?

Before LCEL, connecting components required verbose, specialized wrapper classes (like `LLMChain`). With LCEL, it is as simple as:

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

prompt = ChatPromptTemplate.from_template("Tell me a short joke about {topic}")
model = ChatOpenAI()
output_parser = StrOutputParser()

# The LCEL chain:
chain = prompt | model | output_parser

# Execution
result = chain.invoke({"topic": "bears"})
```

---

### Why is it used? (Key Benefits)

LangChain created LCEL to solve common issues when moving LLM prototypes into production. Every chain built with LCEL automatically inherits the following capabilities:

#### 1. First-Class Streaming Support
With LCEL, you get streaming out-of-the-box. Instead of waiting for the full response from the LLM, you can stream tokens to the user as they are generated using `.stream()`, significantly reducing perceived latency.

#### 2. Native Asynchronous & Synchronous Support
Any chain written in LCEL can be called synchronously (for scripts and prototyping using `.invoke()`) or asynchronously (for high-concurrency production servers using `.ainvoke()`) without rewriting any code.

#### 3. Optimized Parallel Execution
LCEL automatically executes steps in parallel whenever possible. For example, if your chain needs to retrieve documents from two different databases or run two separate prompts, LCEL can execute them concurrently using `RunnableParallel`, minimizing overall response time.

#### 4. Built-in Fallbacks and Retries
Reliability is a major challenge with external LLM APIs. LCEL allows you to easily attach fallbacks and retries to any step. If OpenAI's API fails or encounters a rate limit, the chain can automatically fall back to Anthropic or another provider:
```python
chain = prompt | (openai_model.with_fallbacks([anthropic_model])) | parser
```

#### 5. Seamless Observability (LangSmith Integration)
Because LCEL enforces a standardized pipeline, all steps automatically log inputs, outputs, and execution times to **LangSmith** (LangChain’s tracing and debugging platform) without requiring manual logging code.

#### 6. Standardized Interface (`Runnable`)
All LCEL components implement a standard protocol called the `Runnable` interface. This eliminates the confusion of legacy chains (where different components used `.predict()`, `.run()`, or `.__call__()`). In LCEL, every component and chain consistently uses:
* `.invoke()` / `.ainvoke()`
* `.stream()` / `.astream()`
* `.batch()` / `.abatch()`

### Summary
LCEL is used because it transforms complex, messy LLM glue code into a **clean, readable, and production-ready architecture** with automatic streaming, parallelism, error handling, and tracing built right in.

---

## Q6 - B_basic_rag (gemini-flash-latest)

**Question:** What is LCEL (LangChain Expression Language) and why is it used?

**Retrieved:** L8.pdf p.32; L5.pdf p.13; L5.pdf p.22; L5.pdf p.2

**Answer:**

Based on the provided context:

**What LCEL is:**
* LangChain Expression Language (LCEL) is a syntax that uses the pipe operator (`|`) to chain components (such as prompts, models, and parsers) together into a data pipeline, where the output of one component is fed as the input to the next (e.g., `prompt | model` or `chat_prompt | model | parser`).

**Why it is used:**
* It makes it easy to chain agents and tools together (such as when building custom agents).
* It allows you to construct and invoke sequential data pipelines combining prompts, models, and output parsers.

---

## Q6 - C_engineered_rag (gemini-flash-latest)

**Question:** What is LCEL (LangChain Expression Language) and why is it used?

**Retrieved:** L8.pdf p.32; L5.pdf p.13; L5.pdf p.22; L5.pdf p.2

**Answer:**

Relevant parts: The relevant context comes from [L5.pdf, p.13], which defines LCEL and explains how it chains components into a pipeline, and [L8.pdf, p.32], which describes why it is used for agents and tools.

Answer: LangChain Expression Language (LCEL) is a method that uses the `|` pipe operator to chain components into a data pipeline, feeding the output of one component as input into the next [L5.pdf, p.13]. It is used because it makes it easy to chain agents and tools together [L8.pdf, p.32]. It is also used to assemble complete workflows consisting of elements like prompt templates, models, and output parsers in a specific order [L5.pdf, p.13, p.22].

---

## Q7 - A_no_rag (gemini-flash-latest)

**Question:** Why is chunking necessary when working with long documents?

**Answer:**

Chunking—the process of breaking down a large text into smaller, manageable segments—is a foundational step in document processing, Natural Language Processing (NLP), and Retrieval-Augmented Generation (RAG). 

It is necessary for several key technical and practical reasons:

---

### 1. Model Token and Context Limits
* **Embedding Model Constraints:** Most text embedding models (e.g., BERT-based models, OpenAI embeddings) have strict input limits, often between 512 and 8,192 tokens. A long document (such as a 100-page PDF) simply cannot be encoded into a single vector without truncating most of the content.
* **LLM Context Windows:** While Large Language Models (LLMs) continue to expand their context windows (e.g., 32k, 128k, or 1M+ tokens), feeding entire documents into a prompt is often impractical, slow, and expensive.

---

### 2. Semantic Precision and Embedding Quality
* **Dilution of Meaning:** When you compress an entire document into a single vector embedding, specific facts and nuanced points get "averaged out" or lost. 
* **Targeted Similarity:** Smaller, semantically coherent chunks (e.g., a single paragraph or a specific section) allow the embedding to capture distinct ideas. This makes it much easier to match a user's specific query to the exact piece of text that answers it.

---

### 3. Improved Retrieval Precision in RAG
* **High Signal-to-Noise Ratio:** If a user asks, *"What was the company's net revenue in Q3?"*, they need a specific financial paragraph, not a 200-page annual report. 
* **Reduced Hallucinations:** Providing the LLM with only the relevant chunks (rather than an entire document filled with irrelevant data) reduces noise, prevents distractions, and significantly lowers the likelihood of the model hallucinating.

---

### 4. Mitigating the "Lost in the Middle" Problem
* Research shows that LLMs do not process all parts of a long context equally. They tend to recall information at the very beginning and very end of a prompt effectively, but often miss or fail to reason over details buried in the middle of a massive context. 
* Providing a small, targeted chunk directly in the prompt ensures that the critical information is prioritized and attended to accurately.

---

### 5. Cost and Latency Optimization
* **Inference Cost:** LLM API pricing is based on the number of input tokens. Passing entire documents repeatedly burns through token budgets rapidly.
* **Latency:** The more tokens an LLM has to ingest, the slower the Time to First Token (TTFT). Chunking allows systems to retrieve and pass only a few hundred tokens, ensuring fast, cost-effective responses.

---

### Summary
Chunking is necessary because it bridges the gap between **large volumes of unstructured information** and the **limited, precision-dependent architectures of embedding models and LLMs**, ensuring faster, cheaper, and more accurate retrieval and generation.

---

## Q7 - B_basic_rag (gemini-flash-lite-latest)

**Question:** Why is chunking necessary when working with long documents?

**Retrieved:** L4.pdf p.24; L4.pdf p.27; L4.pdf p.23; L4.pdf p.21

**Answer:**

Based on the provided context, chunking is necessary for long documents for the following reasons:

* **To fit within limits:** It allows large documents to fit within the LLM's context window and token limits (which short documents or whole long documents may exceed).
* **To improve efficiency:** It reduces API costs and latency.
* **To enhance processing:** It improves processing performance and focus by breaking complex or large pieces of text into smaller, manageable units (using a "divide and conquer" approach).

---

## Q7 - C_engineered_rag (gemini-flash-lite-latest)

**Question:** Why is chunking necessary when working with long documents?

**Retrieved:** L4.pdf p.24; L4.pdf p.27; L4.pdf p.23; L4.pdf p.21

**Answer:**

Relevant parts: The introduction to text chunking outlines why chunking is necessary, and the summarization pipeline explains how documents often exceed context windows [L4.pdf, p.21, 23].

Answer: Chunking is necessary when working with large documents primarily to ensure they fit within the LLM's context window [L4.pdf, p.23]. Additionally, breaking down large texts helps reduce API costs and latency, improves processing performance and focus, and allows for the processing of books and long reports using a "divide and conquer" summarization pipeline [L4.pdf, p.21, 23].

---

## Q8 - A_no_rag (gemini-flash-lite-latest)

**Question:** What is a hallucination in the context of LLMs?

**Answer:**

In the context of Large Language Models (LLMs), a **hallucination** refers to a phenomenon where the AI generates a response that is factually incorrect, nonsensical, or entirely fabricated, yet presents it with a high degree of confidence and fluency. 

Instead of admitting it does not know the answer, the model creates plausible-sounding falsehoods.

### Key Characteristics of LLM Hallucinations:
* **Plausibility:** The generated text usually sounds grammatically correct, authoritative, and realistic, making it difficult for users to spot the error without fact-checking.
* **Fabrication of Details:** This can include inventing fake historical events, citing non-existent scientific papers, making up URLs, or attributing false quotes to real people.

### Why Do Hallucinations Happen?
LLMs are not search engines or databases; they are **probabilistic text predictors**. They do not "know" facts in the human sense. Instead, they generate text by predicting the most statistically likely sequence of words based on the patterns they learned during training. If the training data contains gaps, biases, or misinformation, or if the prompt is ambiguous, the model simply predicts what *sounds* like the right answer rather than retrieving the actual truth.

### Common Examples:
* **The "Fake Citation" Problem:** Asking an LLM for academic sources on a topic, resulting in it generating titles of papers and authors that look completely real but do not actually exist.
* **Confabulation:** A user asks, "Tell me about the time Abraham Lincoln invented the internet," and instead of correcting the premise, the LLM fabricates a story about it.

---

## Q8 - B_basic_rag (gemini-flash-lite-latest)

**Question:** What is a hallucination in the context of LLMs?

**Retrieved:** L6.pdf p.3; L5.pdf p.26; L4.pdf p.16; L8.pdf p.3

**Answer:**

Based on the provided context, there is no explicit definition of what a "hallucination" is. However, the text mentions that the primary use case of a vector database in LLMs is to "Decrease hallucinations by referencing external data, improving response accuracy and quality" ([L6.pdf, p.3]).

---

## Q8 - C_engineered_rag (gemini-flash-lite-latest)

**Question:** What is a hallucination in the context of LLMs?

**Retrieved:** L6.pdf p.3; L5.pdf p.26; L4.pdf p.16; L8.pdf p.3

**Answer:**

Relevant parts: The context mentions that the primary use case of a vector database in LLMs is to decrease hallucinations by referencing external data [L6.pdf, p.3], but it does not define what a hallucination actually is.

Answer: This is not covered in the lecture material.

---

## Q9 - A_no_rag (gemini-flash-lite-latest)

**Question:** What is chain-of-thought prompting?

**Answer:**

**Chain-of-thought (CoT) prompting** is a technique used in large language models (LLMs) where the model is prompted to break a complex problem down into a series of intermediate reasoning steps before arriving at a final answer. 

Instead of jumping straight from the input question to the final output (e.g., "The answer is 42"), a chain-of-thought prompt encourages the model to "show its work" (e.g., "First, we calculate X. Then, we add Y. Therefore, the answer is 42").

Here is a breakdown of how it works and why it is useful:

### 1. Standard Prompting vs. Chain-of-Thought
*   **Standard Prompting:** 
    * *Question:* "Roger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can has 3 tennis balls. How many tennis balls does he have now?"
    * *Model Output:* "11" (Often wrong, because the model rushed the math).
*   **Chain-of-Thought Prompting:**
    * *Question:* "Roger has 5 tennis balls. He buys 2 more cans of tennis balls. Each can has 3 tennis balls. Let's think step by step."
    * *Model Output:* "Roger started with 5 balls. 2 cans with 3 balls each is $2 \times 3 = 6$ balls. $5 + 6 = 11$ balls. The answer is 11."

### 2. Types of CoT Prompting
*   **Few-Shot CoT:** Providing the model with a few examples of questions that include both the step-by-step reasoning and the final answer, guiding the model to follow the same pattern for a new question.
*   **Zero-Shot CoT:** Simply adding a trigger phrase to the end of a prompt, such as **"Let's think step by step,"** which forces the model to generate its own reasoning path without needing prior examples.

### 3. Why is it Effective?
*   **Improves Accuracy on Complex Tasks:** It drastically improves performance on tasks that require multi-step logic, such as arithmetic, commonsense reasoning, and symbolic manipulation.
*   **Reduces Errors:** By breaking a problem into smaller parts, the model is less likely to make logical leaps or calculation mistakes.
*   **Transparency and Debugging:** It allows human users to see *how* the model reached a conclusion, making it much easier to spot where a mistake occurred if the final answer is wrong.

---

## Q9 - B_basic_rag (gemini-flash-lite-latest)

**Question:** What is chain-of-thought prompting?

**Retrieved:** L8.pdf p.2; L8.pdf p.3; L8.pdf p.5; L8.pdf p.37

**Answer:**

Based on the provided context, Chain-of-Thought (CoT) prompting is a prompting technique that guides a Large Language Model (LLM) through a series of logical steps to solve a complex problem. Instead of asking for a direct answer, it asks the model to "think aloud," which turns the LLM from a statistical parrot into a step-by-step problem solver.

---

## Q9 - C_engineered_rag (gemini-flash-lite-latest)

**Question:** What is chain-of-thought prompting?

**Retrieved:** L8.pdf p.2; L8.pdf p.3; L8.pdf p.5; L8.pdf p.37

**Answer:**

Relevant parts: The definition and characteristics of Chain-of-Thought (CoT) reasoning are found on page 2 of L8.pdf.

Answer: Chain-of-Thought (CoT) is a prompting technique that guides a Large Language Model (LLM) through a series of logical steps to solve complex problems [L8.pdf, p.2]. Instead of asking for a direct answer, it instructs the model to think aloud, which is particularly useful for multi-step problems where context and reasoning are critical [L8.pdf, p.2]. Ultimately, CoT transforms the LLM from a statistical parrot into a step-by-step problem solver [L8.pdf, p.2].

---

## Q10 - A_no_rag (gemini-flash-lite-latest)

**Question:** Who won the 2018 FIFA World Cup?

**Answer:**

**France** won the 2018 FIFA World Cup, defeating Croatia 4-2 in the final.

---

## Q10 - B_basic_rag (gemini-flash-lite-latest)

**Question:** Who won the 2018 FIFA World Cup?

**Retrieved:** L8.pdf p.8; L6.pdf p.30; L8.pdf p.1; L4.pdf p.22

**Answer:**

Based on the provided context, there is no mention of who won the 2018 FIFA World Cup.

---

## Q10 - C_engineered_rag (gemini-flash-lite-latest)

**Question:** Who won the 2018 FIFA World Cup?

**Retrieved:** L8.pdf p.8; L6.pdf p.30; L8.pdf p.1; L4.pdf p.22

**Answer:**

Relevant parts: The provided lecture materials contain information on autonomous agents, prompting strategies, RAG, and summarization pipelines, but do not mention sports tournaments or the 2018 FIFA World Cup.

Answer: This is not covered in the lecture material.

---

## Q11 - A_no_rag (gemini-flash-lite-latest)

**Question:** What grade do I need to pass this course?

**Answer:**

I don't know! Because I don't have access to your specific class, syllabus, or teacher, I can't tell you the exact grade you need to pass. 

To find out, you can check:
1. **Your syllabus:** Look for the grading scale or "passing grade" requirement (usually a D- or a C-, depending on whether it's a high school, college, or major-required course).
2. **Your student portal/LMS (like Canvas, Blackboard, or Google Classroom):** Check your current grade and the course setup.
3. **Your teacher or professor:** Send them a quick email or ask after class.

---

## Q11 - B_basic_rag (gemini-flash-lite-latest)

**Question:** What grade do I need to pass this course?

**Retrieved:** L5.pdf p.28; L4.pdf p.2; L6.pdf p.30; L5.pdf p.26

**Answer:**

Based on the provided context, there is no mention of the grades or requirements needed to pass the course.

---

## Q11 - C_engineered_rag (gemini-flash-lite-latest)

**Question:** What grade do I need to pass this course?

**Retrieved:** L5.pdf p.28; L4.pdf p.2; L6.pdf p.30; L5.pdf p.26

**Answer:**

Relevant parts: The provided lecture materials contain learning objectives, information on evals and LangChain, and RAG approaches, but do not discuss course grading policies.

Answer: This is not covered in the lecture material.

---

