from app.ingestion.pdf_parser import load_pdf_as_documents
from app.ingestion.chunking import chunk_documents
from app.ingestion.embeddings import get_embedding_model
from app.vectorstore.faiss_db import create_faiss_index, load_faiss_index
from app.core.nim_llm import generate_answer
from app.services.reranker import rerank

def ingest_pdf(pdf_path: str):
    docs = load_pdf_as_documents(pdf_path)
    chunks = chunk_documents(docs)
    embeddings = get_embedding_model()
    create_faiss_index(chunks, embeddings)


def answer_query(question: str):
    embeddings = get_embedding_model()
    db = load_faiss_index(embeddings)

    # 🔹 Get docs WITH similarity scores
    docs_with_scores = db.similarity_search_with_score(
        question,
        k=4
    )

    print("\n🔍 FAISS SIMILARITY SCORES")
    for doc, score in docs_with_scores:
        print(f"Score: {score:.4f} | Source: {doc.metadata.get('source')}")

    # 🔹 Cross-encoder reranking
    reranked_docs = rerank(question, docs_with_scores, top_k=2)

    print("\n🎯 CROSS-ENCODER RE-RANKED SCORES")
    for rank, (doc, _, ce_score) in enumerate(reranked_docs, start=1):
        print(f"Rank {rank} | CE Score: {ce_score:.4f}")

    # 🔹 Build final context
    context = "\n\n".join([doc.page_content for doc, _, _ in reranked_docs])

    return generate_answer(context, question)
