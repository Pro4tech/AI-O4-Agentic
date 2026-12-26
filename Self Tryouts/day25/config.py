from dotenv import load_dotenv
import logging
import os
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s - %(message)s"
)

load_dotenv()
KNOWLEDGE_BASE = os.getenv('KNOWLEDGE_BASE', 'knowledge-base')
CHROMA_DB = os.getenv('CHROMA_DB', 'chroma_db')
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
CHUNK_OVERLAP_SIZE = int(os.getenv("CHUNK_OVERLAP", 200))
HF_MODEL_NAME = os.getenv("HF_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")
CHROMA_COLLECTION_NAME = os.getenv("CHROMA_COLLECTION_NAME", "knowledge")