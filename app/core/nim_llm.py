import requests
from app.core.config import NIM_API_KEY, NIM_BASE_URL, MODEL_NAME

def generate_answer(context: str, question: str):
    headers = {
        "Authorization": f"Bearer {NIM_API_KEY}",
        "Content-Type": "application/json"
    }

    print("API KEY PRESENT:", bool(NIM_API_KEY))
    print("API KEY LENGTH:", len(NIM_API_KEY) if NIM_API_KEY else 0)
    print("URL:", NIM_BASE_URL)


    payload = {
    "model": MODEL_NAME,
    "messages": [
        {
            "role": "system",
            "content": (
                "You are a question-answering assistant. "
                "Answer strictly and only using the provided context. "
                "If the answer is not present in the context, respond with exactly: "
                "'The answer is not available in the provided context.' "
                "Do not use outside knowledge."
            )
        },
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion:\n{question}"
        }
    ],
    "temperature": 0.1
}


    response = requests.post(NIM_BASE_URL, headers=headers, json=payload)
    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]
