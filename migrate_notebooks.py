import json
import sys
import os

def migrate_notebook(filepath):
    print(f"Migrating {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    changed = False
    
    replacements = [
        ("from llama_index.llms.openai import OpenAI", "from llama_index.llms.gemini import Gemini"),
        ("from llama_index.embeddings.openai import OpenAIEmbedding", "from llama_index.embeddings.gemini import GeminiEmbedding"),
        ('OpenAI(model="gpt-4o-mini", temperature=0.1)', 'Gemini(model="models/gemini-1.5-flash", temperature=0.1)'),
        ('OpenAI(model="gpt-4o-mini")', 'Gemini(model="models/gemini-1.5-flash")'),
        ('OpenAIEmbedding(\n    model="text-embedding-3-small",\n    dimensions=1536\n)', 'GeminiEmbedding(\n    model="models/text-embedding-004"\n)'),
        ('OpenAIEmbedding(\n    model="text-embedding-3-small",\n    dimensions=1536,\n)', 'GeminiEmbedding(\n    model="models/text-embedding-004"\n)'),
        ('model="text-embedding-3-small"', 'model="models/text-embedding-004"'),
        ('model="gpt-4o-mini"', 'model="models/gemini-1.5-flash"'),
        ('dimensions=1536', '# dimensions=768'),
        ('os.getenv("OPENAI_API_KEY")', 'os.getenv("GOOGLE_API_KEY")'),
        ('"OPENAI_API_KEY"', '"GOOGLE_API_KEY"'),
        ('OpenAI API key', 'Google API key'),
        ('OPENAI_API_KEY', 'GOOGLE_API_KEY'),
    ]

    for cell in nb.get('cells', []):
        if cell.get('cell_type') == 'code':
            new_source = []
            for line in cell.get('source', []):
                new_line = line
                
                # Apply replacements from the list
                for old, new in replacements:
                    new_line = new_line.replace(old, new)
                
                # Check for OpenAI constructor usage not caught above (fallback)
                if 'OpenAI(' in new_line and 'llama_index' not in new_line:
                     new_line = new_line.replace('OpenAI(', 'Gemini(')

                if 'OpenAIEmbedding(' in new_line and 'llama_index' not in new_line:
                     new_line = new_line.replace('OpenAIEmbedding(', 'GeminiEmbedding(')


                if new_line != line:
                    changed = True
                new_source.append(new_line)
            cell['source'] = new_source

    if changed:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(nb, f, indent=1)
        print(f"Updated {filepath}")
    else:
        print(f"No changes needed for {filepath}")

if __name__ == "__main__":
    notebooks = [
        "01_setup_and_basics.ipynb",
        "02_documents_and_chunking.ipynb",
        "03_indexing_and_simple_queries.ipynb",
        "Evaluating_the_Ideal_Chunk_Size_for_a_RAG_System_using_LlamaIndex.ipynb",
        "advanced_retrieval copy.ipynb",
        "hybrid_search_and_reranking copy.ipynb"
    ]
    
    for nb_file in notebooks:
        if os.path.exists(nb_file):
            migrate_notebook(nb_file)
        else:
            print(f"File not found: {nb_file}")
