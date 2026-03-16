from fastapi import APIRouter
from ai_engine.proactive_engine import generate_proactive_message

router = APIRouter()


@router.get("/proactive")
def proactive():

    message = generate_proactive_message()

    return {
        "message": message
    }