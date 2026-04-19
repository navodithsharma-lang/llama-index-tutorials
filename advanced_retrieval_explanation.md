# Advanced Retrieval Techniques in LlamaIndex
## Notebook Explanation: `advanced_retrieval.ipynb`

This document provides a detailed explanation of the concepts and code covered in the "Advanced Retrieval" notebook. This notebook focuses on moving beyond simple vector similarity search to more sophisticated retrieval strategies that improve precision, recall, and relevance.

---

### 1. RecursiveRetriever: Hierarchical Retrieval
**Concept:**
Real-world documents often have a hierarchical structure (e.g., Book -> Chapter -> Section). Flattening everything into chunks can lose context. `RecursiveRetriever` allows you to retrieve at a high level (summary/abstract) first, and then "drill down" to the specific details if the high-level node is relevant.

**How it works in the notebook:**
1.  **Data Structure:** Research papers are structured with a top-level "Abstract" and detailed "Sections".
2.  **Indexing:**
    *   **Detail Index:** A Vector Index is created for the *sections* of each paper.
    *   **Summary Node:** An `IndexNode` is created for each paper's *abstract*. Crucially, this node points to the *Detail Index* (via `index_id`).
    *   **Top-Level Index:** A Vector Index is created containing only these *Summary Nodes*.
3.  **Retrieval Flow:**
    *   The query searches the **Top-Level Index** (Abstracts) first.
    *   If an Abstract matches, the retriever follows the link to the **Detail Index** (Sections).
    *   It then searches the sections to find the specific relevant text.

**Benefit:** drastically reduces "noise" by first filtering at the document level before searching for specific snippets.

### 2. QueryFusionRetriever: Combining Strategies
**Concept:**
No single retrieval strategy is perfect. Some queries benefit from high precision (strict matching), others from high recall (broad matching), or keyword search. `QueryFusionRetriever` runs multiple retrievers and combines their results.

**How it works in the notebook:**
1.  **Multiple Retrievers:** Two vector retrievers are created:
    *   *Precision-focused*: Returns top-5 results (strict).
    *   *Recall-focused*: Returns top-8 results (broad).
2.  **Fusion Algorithm:** It uses **Reciprocal Rank Fusion (RRF)**.
    *   RRF ranks documents based on their position in *both* lists.
    *   Documents appearing near the top implementation of *both* retrievers get the highest score.
    *   Formula: `score = sum(1 / (k + rank_i))`

**Benefit:** Robustness. It favors documents that are agreed upon by multiple methods, reducing outliers.

### 3. Custom Retriever: CitationBoostRetriever
**Concept:**
Sometimes relevance isn't just about semantic similarity. You might have domain-specific signals (e.g., popularity, date, citations, user rating). LlamaIndex allows you to subclass `BaseRetriever` to implement custom scoring logic.

**How it works in the notebook:**
1.  **Class Definition:** A class `CitationBoostRetriever` is defined.
2.  **Logic:**
    *   It first gets standard results from a base vector retriever.
    *   It extracts the `citations` metadata from each result.
    *   It calculates a "Citation Score" (normalized by the max citations in the results).
    *   **Final Score = (0.7 * Geometric Score) + (0.3 * Citation Score)**
3.  **Result:** Highly cited papers get a boost in ranking, even if their semantic match is slightly lower.

**Benefit:** Allows injecting business logic or domain knowledge into the ranking process.

### 4. Query Transformation: HyDE
**Concept:**
**Hypothetical Document Embeddings (HyDE)** addresses the "vocabulary mismatch" problem. A user's query might be short or vague ("limitations of RNNs"), while the answer might be technical.
Instead of embedding the *query*, HyDE asks an LLM to "hallucinate" a hypothetical answer, and embeds *that*.

**How it works in the notebook:**
1.  **Step 1:** LLM generates a hypothetical answer to "What are the limitations of recurrent neural networks?".
    *   *Hypothetical:* "RNNs struggle with long-term dependencies and vanishing gradients..."
2.  **Step 2:** The system embeds this hypothetical text.
3.  **Step 3:** This vector is used to search the real documents.

**Benefit:** Finds documents that look like the *answer* rather than documents that look like the *question*.

### 5. Complex Metadata Filtering
**Concept:**
Vector search finds "similar" things, but sometimes you need strict filtering (e.g., "only papers from 2019").

**How it works in the notebook:**
*   **Logical Operators:**
    *   **AND**: `year >= 2017` AND `category == 'transformers'`
    *   **OR**: `citations > 10000` OR `year >= 2020`
*   **Implementation:** Using `MetadataFilters`, `MetadataFilter`, and `FilterCondition`.

**Benefit:** Essential for limiting search scope in production (e.g., per-user data, date ranges).

### 6. Retrieval Evaluation
**Concept:**
How do you know if your retriever is good? You need metrics.

**Metrics used:**
1.  **Precision@K:** Out of the top K items retrieved, how many are actually relevant? (Quality)
2.  **Recall@K:** Out of all relevant items in the database, how many did we find in the top K? (Coverage)

**How it works in the notebook:**
*   A test set is defined: queries + list of "known relevant" document titles.
*   The system runs the queries and checks if the correct titles appear in the results.

---

### Summary
This notebook demonstrates that "RAG" is more than just `index.as_query_engine()`. By layering **hierarchical structure**, **multiple retrieval strategies**, **custom scoring**, **query transformations**, and **precise filtering**, you can build a system that is accurate, robust, and aligned with specific business needs.
