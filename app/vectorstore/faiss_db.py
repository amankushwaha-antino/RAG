from langchain_community.vectorstores import FAISS
from app.core.config import FAISS_DIR


from app.core.config import FAISS_DIR
import os

# def create_faiss_index(docs, embeddings):
#     db = FAISS.from_documents(docs, embeddings)
#     db.save_local(FAISS_DIR)
#     return db

def create_faiss_index(docs, embeddings):
    index_file = os.path.join(FAISS_DIR, "index.faiss")

    if os.path.exists(index_file):
        db = FAISS.load_local(
            FAISS_DIR,
            embeddings,
            allow_dangerous_deserialization=True
        )
        db.add_documents(docs)
    else:
        db = FAISS.from_documents(docs, embeddings)

    db.save_local(FAISS_DIR)
    return db



def load_faiss_index(embeddings):
    return FAISS.load_local(
        FAISS_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )
