from fastapi import APIRouter, UploadFile, File, HTTPException
from app.utils.document_utils import extract_text_from_pdf
from app.utils.ai_utils import ask_gpt

router = APIRouter(prefix="/pdf", tags=["PDF"])

@router.post("/summarize")
async def summarize_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    file_bytes = await file.read()
    text = extract_text_from_pdf(file_bytes)

    if not text.strip():
        raise HTTPException(status_code=400, detail="No readable text found in the PDF.")

    prompt = (
        "You are an assistant that summarizes PDF documents.\n\n"
        "Summarize the following PDF content into 5 bullet points:\n\n"
        f"{text}"
    )

    summary = ask_gpt(prompt)
    return {"summary": summary}
