import os

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"local_files_only": True},
)

# Folder containing this file (rag/)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Absolute path to rag/chroma_db
CHROMA_PATH = os.path.join(CURRENT_DIR, "chroma_db")

vectorstore = Chroma(
    collection_name="pdf_collection",
    persist_directory=CHROMA_PATH,
    embedding_function=embedding_model,
)
