import json
import os

def migrate_notebook(filepath):
    print(f"Migrating {filepath} to Ollama...")
    with open(filepath, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    changed = False
    
    # Specific replacements for this migration
    replacements = [
        ("from llama_index.llms.gemini import Gemini", "from llama_index.llms.ollama import Ollama"),
        ("from llama_index.embeddings.gemini import GeminiEmbedding", "from llama_index.embeddings.ollama import OllamaEmbedding"),
        ('Settings.llm = Gemini(model="models/gemini-1.5-flash", temperature=0.1)', 'Settings.llm = Ollama(model="llama3.2", request_timeout=360.0)'),
        ('Settings.embed_model = GeminiEmbedding(\n    model="models/text-embedding-004",\n    # dimensions=768\n)', 'Settings.embed_model = OllamaEmbedding(\n    model_name="nomic-embed-text",\n    base_url="http://localhost:11434",\n    ollama_additional_kwargs={"mirostat": 1},\n)'),
    ]

    for cell in nb.get('cells', []):
        if cell.get('cell_type') == 'code':
            new_source = []
            source_list = cell.get('source', [])
            # Join source to handle multi-line replacements if needed, but here simple line-by-line or block replacement might be better.
            # However, json stores source as a list of strings (lines).
            # Let's try to join, replace, and split back, but be careful about newlines.
            
            full_source = "".join(source_list)
            original_source = full_source
            
            for old, new in replacements:
                full_source = full_source.replace(old, new)
            
            if full_source != original_source:
                changed = True
                # cell['source'] expects a list of lines. 
                # We need to ensure we keep the format roughly correct.
                # The splitlines() might remove \n at the end of lines if we are not careful.
                # Actually, standard is usually keeping \n at end of strings in the list.
                
                # Let's just use the replaced string and split it keeping ends.
                # But python splitlines(keepends=True) is good.
                cell['source'] = full_source.splitlines(keepends=True)

    if changed:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(nb, f, indent=1)
        print(f"Updated {filepath}")
    else:
        print(f"No changes made to {filepath}")

if __name__ == "__main__":
    notebook_path = "02_documents_and_chunking.ipynb"
    if os.path.exists(notebook_path):
        migrate_notebook(notebook_path)
    else:
        print(f"File not found: {notebook_path}")
