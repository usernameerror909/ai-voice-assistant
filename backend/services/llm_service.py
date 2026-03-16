import requests


def generate_response(messages):

    url = "http://localhost:11434/api/chat"

    payload = {
        "model": "llama3",

        "messages": messages,

        "stream": False,

        "options": {
            "temperature": 0.7,     # natural replies
            "top_p": 0.9,
            "num_predict": 60       # limits response length
        }
    }

    try:

        response = requests.post(url, json=payload)

        data = response.json()

        reply = data["message"]["content"]

        # Safety trim if model still gives long answer
        reply = reply.strip()

        # limit to 2 sentences max
        sentences = reply.split(".")
        reply = ".".join(sentences[:2]).strip()

        return reply

    except Exception as e:

        print("LLM Error:", e)

        return "Sorry Sanyam, mujhe thoda issue aa gaya."