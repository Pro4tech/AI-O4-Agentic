import logging
from dotenv import load_dotenv
import os

from pathlib import Path

# set the logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s - %(message)s"
)

# load all the env variables from .env file
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")
load_dotenv()

# prepare the configuration
LLM_MODEL = os.getenv('LLM_MODEL', 'llama3.2:3b')
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'nomic-embed-text:latest')
CHROMA_DB = str(BASE_DIR / os.getenv('CHROMA_DB', 'chroma_db'))
CHROMA_COLLECTION = os.getenv('CHROMA_COLLECTION', 'it_support')
KNOWLEDGE_BASE = str(BASE_DIR / os.getenv('KNOWLEDGE_BASE', 'knowledge-base'))
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
CHUNK_OVERLAP_SIZE = int(os.getenv("CHUNK_OVERLAP_SIZE", 200))