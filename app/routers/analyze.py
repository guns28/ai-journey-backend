from fastapi import APIRouter
from app.models.text_models import TextInput
from app.utils.ai_utils import ask_gpt_json
from app.utils.text_utils import normalize_whitespace

router = APIRouter(prefix="/analyze", tags=["Analyze"])

@router.post("")
def analyze(body: TextInput):
    cleaned = normalize_whitespace(body.text)

    data = ask_gpt_json(
        f"""Analyze the text below and return JSON with:
        - tone
        - language
        - summary
        
        Text:
        {cleaned}
        """
    )

    return {"analysis": data}
