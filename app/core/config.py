import os

BASE_DIR = os.getcwd()

PDF_DIR = os.path.join(BASE_DIR, "data/pdfs")
FAISS_DIR = os.path.join(BASE_DIR, "data/faiss")

os.makedirs(PDF_DIR, exist_ok=True)
os.makedirs(FAISS_DIR, exist_ok=True)

NIM_API_KEY = os.getenv("NIM_API_KEY")
NIM_BASE_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
MODEL_NAME = "meta/llama-3.1-70b-instruct"
