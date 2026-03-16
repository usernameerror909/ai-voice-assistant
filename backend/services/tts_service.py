import edge_tts
import uuid

VOICE = "en-US-GuyNeural"

async def generate_voice(text):

    filename = f"voice_{uuid.uuid4().hex}.mp3"

    communicate = edge_tts.Communicate(
        text,
        VOICE,
        rate="+15%",
        pitch="+25Hz"
    )

    await communicate.save(filename)

    return filename