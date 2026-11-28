import glob 
import os

def load_document(file_path):
    with open(file_path, "r", encoding='utf-8') as file:
        content = file.read()
        return content

def load_knowledge_base(directory):
    all_content = []
    files = glob.glob(f"{directory}/*.md")
    for file in files:
        document = {}
        document["filename"] = os.path.basename(file)
        document["content"] = load_document(file)
        all_content.append(document)
    return all_content
    
def chunk_text(text, chunk_size = 500, overlap = 100):
    pass
print(load_knowledge_base("knowledge_base"))