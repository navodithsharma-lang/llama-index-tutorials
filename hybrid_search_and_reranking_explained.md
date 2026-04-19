# Notebook 5: Hybrid Search & Reranking - Study Guide

## 1. Core Concepts

### Hybrid Search
Combines two mathematical approaches to search:
1.  **Dense Vectors (Semantic):** Good for synonyms, concepts, understanding intent.
2.  **Sparse Vectors (Keyword/BM25):** Good for exact matches, acronyms, specific names.
*   **Alpha Parameter:** Controls the weight. `alpha=1.0` is pure vector, `alpha=0.0` is pure keyword.

### Reranking (Cross-Encoders)
*   **Bi-Encoders (Standard):** Fast but less accurate. Calculates score `dot(vector_a, vector_b)`.
*   **Cross-Encoders (Rerankers):** Slow but highly accurate. Takes pair `(Query, Doc)` and outputs a relevance score.
*   **Pipeline:** Retrieve 50 docs (Hybrid) -> Rerank top 50 (Cross-Encoder) -> Take top 5 for LLM.

## 2. Hybrid + Rerank Pipeline Visualized

```mermaid
graph TD
    Query -->|Dense| V[Vector Search]
    Query -->|Sparse| K[Keyword Search]
    
    V & K -->|Weighted Sum| Candidates[Top 50 Candidates]
    
    Candidates -->|Input Pairs| Reranker[Cross-Encoder Model]
    Query -->|Input Pairs| Reranker
    
    Reranker -->|Re-score| Ranked[Ranked Results]
    Ranked -->|Top 5| LLM[LLM Context]
```

## 3. Code Snippet Highlights

**Qdrant Hybrid Search:**
```python
index.as_query_engine(
    vector_store_query_mode="hybrid", 
    alpha=0.5, # Balance keyword/semantic
    similarity_top_k=10
)
```

**Cohere Reranker:**
```python
from llama_index.postprocessor.cohere_rerank import CohereRerank

reranker = CohereRerank(api_key="...", top_n=5)
query_engine = index.as_query_engine(node_postprocessors=[reranker])
```

## 4. Further Reading & Citations
*   **BM25:** [Okapi BM25 on Wikipedia](https://en.wikipedia.org/wiki/Okapi_BM25)
*   **Cohere Rerank:** [Rerank Blog Post](https://txt.cohere.com/rerank/)
*   **Sentence Transformers:** [Cross-Encoders](https://www.sbert.net/examples/applications/cross-encoder/README.html)
