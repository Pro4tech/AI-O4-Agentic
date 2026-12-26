from config import EMBEDDING_MODEL, CHROMA_COLLECTION, CHROMA_DB, KNOWLEDGE_BASE

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_ollama import OllamaEmbeddings

import logging
from pathlib import Path
from langchain_chroma import Chroma

# logger instance
logger = logging.getLogger(__name__)

# creating embedding model
embedding_model = OllamaEmbeddings(model=EMBEDDING_MODEL)
    
def load_documents():
    # load the documents into the list
    documents = []

    # check if the knowledge base exists
    knowledge_base_directory = Path(KNOWLEDGE_BASE)
    if not knowledge_base_directory.exists():
        logger.warning(f"Knowledge base directory does not exist: {knowledge_base_directory}")
        return documents

    # load the files from the directory
    for file_path in knowledge_base_directory.iterdir():
        if file_path.is_file():
            logger.info(f"reading file: {file_path}")
            loader = TextLoader(str(file_path))
        
            # load contents
            contents = loader.load()
            documents.extend(contents)

    return documents


def split_documents(documents):
    # create the splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    # split the documents
    return splitter.split_documents(documents)

def ingest_all_files():
    # get all the documents
    documents = load_documents()
    if not documents:
        logger.warning("No documents found to ingest.")
        return

    # splitting the documents into chunk
    chunks = split_documents(documents)
    if not chunks:
        logger.warning("No chunks generated from documents.")
        return

    # create the vector store
    vector_store = Chroma(
        persist_directory=CHROMA_DB,
        collection_name=CHROMA_COLLECTION,
        embedding_function=embedding_model
    )

    # add the documents to the vector store
    for index, chunk in enumerate(chunks):
        chunk.metadata.update({
            "chunk_index": index,
            "type": "IT"
        })

    vector_store.add_documents(documents=chunks)

    logger.info('-' * 80)
    logger.info(f"ingestion completed: added {len(chunks)} chunks")

if __name__ == '__main__':
    ingest_all_files()

            