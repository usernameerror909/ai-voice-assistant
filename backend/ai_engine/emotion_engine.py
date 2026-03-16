# backend/ai_engine/emotion_engine.py

def emotion_prompt(emotion: str):

    responses = {
        "sad": "The user seems sad. Respond with empathy and support.",
        "happy": "The user seems happy. Share their excitement.",
        "stressed": "The user seems stressed. Offer reassurance and ask if they want to talk.",
        "angry": "The user seems angry. Stay calm and understanding.",
        "neutral": ""
    }

    return responses.get(emotion, "")