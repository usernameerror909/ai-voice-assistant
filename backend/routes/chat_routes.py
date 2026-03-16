from fastapi import APIRouter
from ai_engine.conversation_engine import process_message
from models.chat_models import ChatRequest
from data.shoolini_knowledge import SHOOLINI_KNOWLEDGE

router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest):

    try:

        user_message = request.message
        user = user_message.lower()

        print("USER:", user_message)

        # CHECK SHOOLINI KNOWLEDGE BASE FIRST
        for question, answer in SHOOLINI_KNOWLEDGE.items():
            if question in user:
                print("AI:", answer)
                return {"reply": answer}

        # OTHERWISE USE AI ENGINE
        ai_reply = process_message(user_message)

        print("AI:", ai_reply)

        return {
            "reply": ai_reply
        }

    except Exception as e:

        print("ERROR:", e)

        return {
            "reply": "Sorry, something went wrong."
        }