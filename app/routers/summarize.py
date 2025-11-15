from fastapi import APIRouter
from app.models.text_models import TextInput
from app.utils.ai_utils import ask_gpt
from app.utils.text_utils import normalize_whitespace

router = APIRouter(prefix="/summarize", tags=["Summarize"])

@router.post("")
def summarize(body: TextInput):
    cleaned = normalize_whitespace(body.text)
    prompt = f"Summarize this text in 3 short bullets:\n{cleaned}"
    result = ask_gpt(prompt)
    return {"summary": result}
