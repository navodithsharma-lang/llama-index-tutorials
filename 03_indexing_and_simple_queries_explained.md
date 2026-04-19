# Notebook 3: Indexing & Simple Queries - Study Guide

## 1. Core Concepts

### Vector Stores
While LlamaIndex has a default in-memory store, production apps use external Vector DBs (Chroma, Qdrant, Pinecone, etc.) for persistence and scale.

### Embeddings

*   **OpenAI/Gemini:** API-based, high quality, pay-per-token.
*   **HuggingFace:** Local execution, free, privacy-preserving.

### Retrievers
*   **VectorIndexRetriever:** Fetches nodes based on cosine similarity.
*   **AutoRetriever:** Uses LLM to infer metadata filters from natural language query (e.g., "papers from 2023" -> `year == 2023`).

## 2. Indexing Architecture Visualized

```mermaid
graph TD
    subgraph Storage
    VS[Vector Store ]
    DocStore[Document Store]
    end

    Nodes -->|Embed| VS
    Nodes -->|Store Content| DocStore

    Query -->|Embed| QVec[Query Vector]
    QVec -->|Similarity Search| VS
    VS -->|Return Node IDs| Retrieval
    Retrieval -->|Fetch Content| DocStore --> Res[Response]
```

## 3. Code Snippet Highlights

**Using ChromaDB:**
```python
import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore

chroma_client = chromadb.EphemeralClient()
chroma_collection = chroma_client.create_collection("quickstart")
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)

storage_context = StorageContext.from_defaults(vector_store=vector_store)
index = VectorStoreIndex.from_documents(documents, storage_context=storage_context)
```

## 4. Further Reading & Citations
*   **Vector Databases:** [Pinecone Learning Center](https://www.pinecone.io/learn/)
*   **ChromaDB:** [Official Docs](https://docs.trychroma.com/)
