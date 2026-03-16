def detect_intent(message: str):

    msg = message.lower()

    # Memory storing
    if "my name is" in msg:
        return "store_name"

    if "remember that" in msg:
        return "store_memory"

    # Reminder intent
    if "remind me" in msg:
        return "set_reminder"

    # Asking about memory
    if "what is my name" in msg:
        return "get_name"

    # General chat
    return "chat"