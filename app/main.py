from fastapi import FastAPI

from app.routers.summarize import router as summarize_router
from app.routers.analyze import router as analyze_router
from app.routers.sentiment import router as sentiment_router
from app.routers.chunks import router as chunks_router
from app.routers.pdf import router as pdf_router   # ⬅️ NEW

app = FastAPI(title="Nouha AI Backend")

app.include_router(summarize_router)
app.include_router(analyze_router)
app.include_router(sentiment_router)
app.include_router(chunks_router)
app.include_router(pdf_router)   # ⬅️ NEW

@app.get("/")
def root():
    return {"message": "Nouha AI backend is running with modular structure 🚀"}
