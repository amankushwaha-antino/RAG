from dotenv import load_dotenv
load_dotenv()   
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware


from fastapi import FastAPI
from app.api.upload import router as upload_router
from app.api.chat import router as chat_router

app = FastAPI(title="Generic RAG System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Be careful in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve HTML file
@app.get("/")
async def root():
    return FileResponse("static/index.html")



# from app.core.autostart import bootstrap_vector_store
# bootstrap_vector_store()
app.include_router(upload_router)
app.include_router(chat_router)
