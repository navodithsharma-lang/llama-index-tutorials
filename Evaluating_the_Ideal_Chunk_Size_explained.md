# Evaluating the Ideal Chunk Size for a RAG System - Study Guide

## 1. Core Concepts

### The Chunk Size Trade-off
*   **Small Chunks (e.g., 128, 256):** precise retrieval but may lack sufficient context for the LLM to answer.
*   **Large Chunks (e.g., 1024, 2048):** rich context but "noisier" retrieval (embedding might be diluted) and higher token cost.

### RAG Evaluation Metrics
We don't guess; we measure. LlamaIndex provides tools to evaluate RAG systems without ground-truth labels using an LLM-as-a-judge (e.g., GPT-4).
1.  **Faithfulness:** Does the answer strictly follow the retrieved context? (Avoids hallucinations).
2.  **Relevancy:** Does the answer actually address the user's query? and is the retrieved context relevant?
3.  **Response Time:** How long does it take? Larger chunks = longer generation time.

## 2. Evaluation Process Visualized

```mermaid
graph TD
    Data[Documents] --> G[Dataset Generator]
    G -->|Generate Questions| Q[Eval Questions]
    
    subgraph Experiment Loop
    Params[Chunk Size List] -->|Iterate| CS[Current Chunk Size]
    CS -->|Build Index| IDX[Vector Index]
    IDX -->|Query| RES[Response]
    RES -->|FaithfulnessEvaluator| M1[Faithfulness Score]
    RES -->|RelevancyEvaluator| M2[Relevancy Score]
    end
    
    M1 & M2 -->|Aggregate| Report[Final Report]
```

## 3. Code Snippet Highlights

**Generating Eval Questions:**
```python
data_generator = DatasetGenerator.from_documents(documents)
eval_questions = data_generator.generate_questions_from_nodes(num=40)
```

**Evaluating Faithfulness:**
```python
evaluator = FaithfulnessEvaluator(service_context=gpt4_context)
result = evaluator.evaluate_response(response=response)
print(result.passing)
```

## 4. Further Reading & Citations
*   **LlamaIndex Evaluation:** [Evaluation Modules](https://docs.llamaindex.ai/en/stable/module_guides/evaluating/)
*   **RAGAS:** [RAG Assessment Framework](https://arxiv.org/abs/2309.15217) (Similar concepts to what is used here).
