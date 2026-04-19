# Notebook 2: Documents & Chunking - Study Guide

## 1. Core Concepts

### Documents vs. Nodes
*   **Documents:** Represent entire files (e.g., a PDF, a text file).
*   **Nodes:** Represent a "chunk" of a document. Nodes are what actually get embedded and indexed. They contain the text chunk and relationships to other nodes (prev, next, parent).

### Chunking Strategies
Splitting text is crucial for retrieval quality.
1.  **Sentence Splitting:** Respects sentence boundaries. Good default.
2.  **Token Splitting:** Splits strictly by token count. Precise but can break sentences.
3.  **Semantic Chunking:** Uses embeddings to find "topic breaks" in text. Keeps thematically related text together.

### Metadata Extraction
Enriching chunks with metadata (Title, Summary, Questions) helps the retriever find the right context.

## 2. Chunking Workflow Visualized

```mermaid
graph LR
    Doc[Document] -->|Split| Nodes
    
    subgraph Strategies
    S1[Sentence Splitter]
    S2[Token Splitter]
    S3[Semantic Splitter]
    end
     
    Nodes --> S1 & S2 & S3
    
    S1 -->|Result| C1[Coherent Sentences]
    S2 -->|Result| C2[Fixed Size Blocks]
    S3 -->|Result| C3[Topic Clusters]
    
    C1 --> Index
    C2 --> Index
    C3 --> Index
```

## 3. Code Snippet Highlights

**Semantic Chunking:**
```python
from llama_index.core.node_parser import SemanticSplitterNodeParser

parser = SemanticSplitterNodeParser(
    buffer_size=1, 
    breakpoint_percentile_threshold=95, 
    embed_model=Settings.embed_model
)

nodes = parser.get_nodes_from_documents(documents)
```

## 4. Further Reading & Citations
*   **LlamaIndex Node Parser:** [Node Parser Modules](https://docs.llamaindex.ai/en/stable/module_guides/loading/node_parsers/)
*   **Semantic Chunking Algorithm:** Generally based on embedding similarity differences.
