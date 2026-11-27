import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

UPLOAD_DIR = "data/uploads"
VECTORSTORE_DIR = "data/vectorstore"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

TOP_K = 4