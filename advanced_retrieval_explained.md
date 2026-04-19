# Notebook 4: Advanced Retrieval - Study Guide

## 1. Core Concepts

This notebook moves beyond simple "top-k" lookup to robust production patterns.

### Recursive Retrieval
Documents often have hierarchy (Document -> Section -> Subsection).
*   **Strategy:** Index the *Summaries* of sections.
*   **Retrieval:** Match the summary first. If it matches, retrieve the *entire* detailed section referenced by that node.
*   **Benefit:** Reduces noise. You check the "Table of Contents" before reading the "Page".

### Query Fusion (Hybrid/Ensemble)
Combining multiple search strategies or query variations.
*   **RRF (Reciprocal Rank Fusion):** A math formula to combine rankings from different retrievers (e.g., Keyword Search + Semantic Search) without normalizing scores.
*   **Benefit:** Robustness. If one method fails, the other might succeed.

### HyDE (Hypothetical Document Embeddings)
*   **Problem:** Queries are short/vague; Documents are long/detailed. Embeddings might not match well.
*   **Solution:** Ask LLM to *hallucinate* a hypothetical answer. Embed that answer. Search for documents similar to the *answer*.

## 2. Advanced Retrieval Visualized

### Recursive Retrieval Flow
```mermaid
graph TD
    Query -->|Search| SummaryIdx[Summary Index]
    SummaryIdx -->|Match| SumNode[Summary Node]
    SumNode -->|Reference| DocIdx[Document/Section Index]
    DocIdx -->|Retrieve| Content[Full Section Content]
    Content --> LLM
```

### Query Fusion Flow
```mermaid
graph TD
    Query -->|Rewrite/Copy| Q1[Query 1]
    Query -->|Rewrite/Copy| Q2[Query 2]
    
    Q1 -->|Retriever A| ResA[Results A]
    Q2 -->|Retriever B| ResB[Results B]
    
    ResA & ResB -->|RRF Algorithm| Fusion[Fused Ranking]
    Fusion -->|Top K| Final[Final Context]
```

## 3. Code Snippet Highlights

**Recursive Retriever:**
```python
recursive_retriever = RecursiveRetriever(
    "vector",
    retriever_dict={"vector": top_level_index.as_retriever(), "paper_id": paper_retriever},
    verbose=True
)
```

**HyDE:**
```python
hyde = HyDEQueryTransform(include_original=True)
query_engine = TransformQueryEngine(query_engine, query_transform=hyde)
```

## 4. Further Reading & Citations
*   **HyDE Paper:** [Precise Zero-Shot Dense Retrieval without Relevance Labels](https://arxiv.org/abs/2212.10496)
*   **Reciprocal Rank Fusion:** [Cormack et al., 2009](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)
