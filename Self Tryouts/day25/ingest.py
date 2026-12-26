from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import KNOWLEDGE_BASE, CHROMA_DB, CHUNK_SIZE, CHUNK_OVERLAP_SIZE,CHROMA_COLLECTION_NAME,HF_MODEL_NAME
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
path = Path(KNOWLEDGE_BASE)

def load_documents():
    documents=[]

    for file in path.glob("*.md"):
        # Read file content
        content = file.read_text()

        # Append the content and source to the documents list
        documents.append({
            "content": content,
            "source": file.name
        })

    return documents

def main():
    # Load Documents
    documents = load_documents()

    # create embedding
    embedding_function=HuggingFaceEmbeddings(model_name=HF_MODEL_NAME)
    # Create the Spillter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP_SIZE,
        length_function=len
    )

    chunks=[]

    # Generate chunk from documents
    for document in documents:
        # Split the content
        chunk = splitter.create_documents(
            [document['content']],
            metadatas=[{"source": document['source']}]
        )

        chunks.extend(chunk)
    
    Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=CHROMA_DB,
        collection_name=CHROMA_COLLECTION_NAME
    )

    # print summary
    print(f"Loaded {len(documents)} documents and created {len(chunks)} chunks in the vector store.")
    print("Vector store is persisted in the directory:", CHROMA_DB)

        
    
if __name__ == '__main__':
    main()
