# database/vector_store.py
import os
from dotenv import load_dotenv
import chromadb
from chromadb.utils import embedding_functions

load_dotenv()

# -----------------------------
# Configuration
# -----------------------------
CHROMA_DIR = os.getenv("CHROMA_DIR", "./chroma_db")

# Chroma embedding function wrapper
# This automatically handles the model loading
embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# -----------------------------
# Initialize Chroma client
# -----------------------------
client = chromadb.PersistentClient(path=CHROMA_DIR)

def get_collection(name="documents"):
    return client.get_or_create_collection(
        name=name,
        embedding_function=embedding_function
    )

def add_document(doc_id, text, metadata=None):
    col = get_collection()
    col.add(
        ids=[doc_id],
        documents=[text],
        metadatas=[metadata or {}]
    )

def search(query, k=3):
    col = get_collection()
    res = col.query(
        query_texts=[query],
        n_results=k,
        include=["documents", "metadatas", "distances"]
    )
    return res