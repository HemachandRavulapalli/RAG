import os
import pickle
import numpy as np
import faiss
import fitz  # PyMuPDF
from sentence_transformers import SentenceTransformer

# Paths for saving index + metadata
INDEX_DIR = "data"
INDEX_PATH = os.path.join(INDEX_DIR, "faiss_index.bin")
META_PATH = os.path.join(INDEX_DIR, "metadata.pkl")

# Embedding model
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# ---------- Document loading ----------
def load_documents(file):
    """Extract text lines from PDF or TXT file"""
    if file.type == "application/pdf":
        text = ""
        pdf = fitz.open(stream=file.read())
        for page_num in range(pdf.page_count):
            page = pdf.load_page(page_num)
            text += page.get_text("text")
        return text.splitlines()
    else:
        return file.getvalue().decode("utf-8").splitlines()

# ---------- Index helpers ----------
def ensure_dirs():
    os.makedirs(INDEX_DIR, exist_ok=True)

def save_index(index, docs):
    """Persist FAISS index + docs metadata"""
    ensure_dirs()
    faiss.write_index(index, INDEX_PATH)
    with open(META_PATH, "wb") as f:
        pickle.dump(docs, f)

def load_index():
    """Load FAISS index + docs"""
    if not os.path.exists(INDEX_PATH) or not os.path.exists(META_PATH):
        return None, []
    index = faiss.read_index(INDEX_PATH)
    with open(META_PATH, "rb") as f:
        docs = pickle.load(f)
    return index, docs

def clear_index():
    """Delete persisted FAISS index + metadata"""
    if os.path.exists(INDEX_PATH):
        os.remove(INDEX_PATH)
    if os.path.exists(META_PATH):
        os.remove(META_PATH)
    return True

# ---------- Index building ----------
def build_vectorstore(docs):
    """Build FAISS index from a list of documents"""
    embeddings = embedder.encode(docs)

    # Ensure embeddings are 2D
    if len(embeddings.shape) == 1:
        embeddings = embeddings.reshape(1, -1)

    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))
    return index, docs

def add_documents(new_docs, existing_index=None, existing_docs=None):
    """Add new docs to an existing index"""
    if existing_index is None or existing_docs is None:
        existing_docs = []
        existing_index = None

    # Embed new docs
    embeddings = embedder.encode(new_docs)

    if len(embeddings.shape) == 1:
        embeddings = embeddings.reshape(1, -1)

    dim = embeddings.shape[1]

    if existing_index is None:
        index = faiss.IndexFlatL2(dim)
    else:
        index = existing_index

    index.add(np.array(embeddings))
    all_docs = existing_docs + new_docs
    return index, all_docs

def index_from_folder(folder_path="documents"):
    """Index all PDF/TXT files in a folder"""
    docs = []
    for fname in os.listdir(folder_path):
        if fname.lower().endswith((".pdf", ".txt")):
            with open(os.path.join(folder_path, fname), "rb") as f:
                if fname.endswith(".pdf"):
                    pdf = fitz.open(stream=f.read())
                    for page_num in range(pdf.page_count):
                        page = pdf.load_page(page_num)
                        docs.append(page.get_text("text"))
                else:
                    docs.append(f.read().decode("utf-8"))
    if not docs:
        return None, []
    return build_vectorstore(docs)

# ---------- Retrieval ----------
def retrieve(query, index, docs, k=3):
    """Retrieve top-k docs"""
    q_emb = embedder.encode([query])

    if len(q_emb.shape) == 1:
        q_emb = q_emb.reshape(1, -1)

    distances, indices = index.search(q_emb, k)
    return [docs[i] for i in indices[0] if i < len(docs)]