import re

def extract_name(message):

    match = re.search(r"my name is (\w+)", message.lower())

    if match:
        return match.group(1)

    return None


def extract_reminder(message):

    if "remind me" in message.lower():
        return message.replace("remind me", "").strip()

    return None