# from fastapi import APIRouter
# from app.services.rag_service import answer_query

# router = APIRouter()

# @router.post("/chat")
# def chat(query: str):
#     answer = answer_query(query)
#     return {"answer": answer}


from fastapi import APIRouter
from pydantic import BaseModel
from app.services.rag_service import answer_query

router = APIRouter()

class ChatRequest(BaseModel):
    query: str

@router.post("/chat")
def chat(req: ChatRequest):
    answer = answer_query(req.query)
    return {
        "answer": answer
    }
