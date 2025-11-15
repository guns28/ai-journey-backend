from fastapi import APIRouter
from app.models.text_models import TextInput
from app.utils.ai_utils import ask_gpt_json

router = APIRouter(prefix="/sentiment", tags=["Sentiment"])

@router.post("")
def sentiment(body: TextInput):
    data = ask_gpt_json(
        f'Classify the sentiment of this text as positive, neutral, or negative: "{body.text}"'
    )
    return {"sentiment": data.get("sentiment") if data else "unknown"}
