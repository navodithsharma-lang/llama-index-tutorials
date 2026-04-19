# Notebook 1: Setup & Basics - Study Guide

## 1. Core Concepts

### LlamaIndex Architecture
LlamaIndex acts as a bridge between your data and Large Language Models (LLMs). It follows a standard pipeline:
1.  **Ingestion:** Loading data from various sources (Documents).
2.  **Indexing:** Parsing documents into manageable chunks (Nodes) and storing them in a queryable format (Index).
3.  **Querying:** Retrieving relevant information from the index and synthesizing a response using an LLM.

### Key Components
*   **Documents:** Container for raw data.
*   **Nodes:** The atomic unit of data in LlamaIndex (chunk of text + metadata).
*   **VectorStoreIndex:** The most common index type. It creates embeddings for nodes and stores them.
*   **QueryEngine:** The interface for asking questions over your data.

## 2. Global Settings (The "New" ServiceContext)
LlamaIndex now uses a global `Settings` object to configure defaults.
*   `Settings.llm`: The LLM used for generation (e.g., Gemini-1.5-Flash, GPT-4o).
*   `Settings.embed_model`: The model used to turn text into vectors.
*   `Settings.chunk_size`: How large each text split should be.

## 3. Workflow Visualized

```mermaid
graph TD
    A[Raw Data] -->|SimpleDirectoryReader| B[Documents]
    B -->|Settings.node_parser| C[Nodes]
    C -->|Settings.embed_model| D[Embeddings]
    D -->|Index Construction| E[VectorStoreIndex]
    E -->|as_query_engine| F[Query Engine]
    
    User[User Query] --> F
    F -->|Retrieval| G[Top-k Similar Nodes]
    G -->|Synthesis| H[Response]
```

## 4. Code Snippet Highlights

**Loading Data:**
```python
documents = SimpleDirectoryReader("./data").load_data()
```

**Creating Index:**
```python
index = VectorStoreIndex.from_documents(documents)
```

**Querying:**
```python
query_engine = index.as_query_engine()
response = query_engine.query("What is LlamaIndex?")
print(response)
```

## 5. Further Reading & Citations
*   **LlamaIndex Documentation:** [High-Level Concepts](https://docs.llamaindex.ai/en/stable/getting_started/concepts/)
*   **RAG Explained:** [Lewis et al., 2020: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)
