# backend/nlp/emotion_detector.py

def detect_emotion(message: str):

    message = message.lower()

    emotions = {
        "sad": ["sad", "depressed", "upset", "lonely"],
        "happy": ["happy", "excited", "great", "good"],
        "stressed": ["stressed", "anxious", "worried"],
        "angry": ["angry", "mad", "frustrated"]
    }

    for emotion, keywords in emotions.items():
        for word in keywords:
            if word in message:
                return emotion

    return "neutral"