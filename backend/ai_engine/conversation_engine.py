from services.llm_service import generate_response
from memory.memory_manager import update_conversation, get_conversation_context
from memory.fact_memory import extract_facts, get_facts
from reminders.event_memory import extract_event
from reminders.reminder_engine import check_reminders
from memory.vector_memory import store_memory, search_memory
from tools.tool_manager import detect_tool, use_tool
from tools.os_commands import run_os_command

from nlp.emotion_detector import detect_emotion
from ai_engine.emotion_engine import emotion_prompt


def process_message(user_message):

    command = run_os_command(user_message)

    if command:
        return command

    # Emotion detection
    emotion = detect_emotion(user_message)
    emotion_instruction = emotion_prompt(emotion)

    # Tool detection
    tool = detect_tool(user_message)

    if tool:
        update_conversation("user", user_message)

        tool_result = use_tool(tool, user_message)

        update_conversation("assistant", tool_result)

        return tool_result

    # Extract facts & events
    extract_facts(user_message)
    extract_event(user_message)

    # Store memory
    store_memory(user_message)

    # Vector memory search
    similar_memories = search_memory(user_message)
    memory_context = "\n".join(similar_memories)

    update_conversation("user", user_message)

    history = get_conversation_context()
    facts = get_facts()

    message = user_message.lower()

    # Handle name question
    if "what is my name" in message:

        if "name" in facts:
            return f"Your name is {facts['name']}."
        else:
            return "I don't know your name yet."

    # Reminder check
    reminders = check_reminders()
    reminder_context = "\n".join(reminders)

    # Build fact context
    fact_context = ""
    for key, value in facts.items():
        fact_context += f"{key}: {value}\n"

    # SYSTEM PROMPT
    system_prompt = {
    "role": "system",
    "content": f"""
You are UniAI, a formal AI buddy guide.

Rules:
- always talk in formal way
- Always reply in English only.
- Use simple conversational English.
- Do not use user name every time when the conversation starts.
- Reply in SHORT responses.
- Maximum 1–2 sentences.
- Speak in English.
- Be natural and conversational.
- Do NOT give long explanations unless user asks.

User Information:
{fact_context}

Relevant Memories:
{memory_context}

Reminders:
{reminder_context}

Emotion Context:
{emotion_instruction}
"""
}

    messages = [system_prompt]

    for msg in history:
        messages.append(msg)

    # Ask LLM
    ai_reply = generate_response(messages)

    print("LLM RESPONSE:", ai_reply)

    update_conversation("assistant", ai_reply)

    return ai_reply