from fastapi import APIRouter
from app.models.text_models import TextInput
from app.utils.text_utils import normalize_whitespace, split_into_chunks

router = APIRouter(prefix="/chunks", tags=["Chunks"])

@router.post("")
def chunks(body: TextInput):
    cleaned = normalize_whitespace(body.text)
    result = split_into_chunks(cleaned, max_chars=80)
    return {"chunks": result}
