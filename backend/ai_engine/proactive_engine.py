import random
from reminders.reminder_engine import check_reminders
from memory.fact_memory import get_facts


def generate_proactive_message():

    reminders = check_reminders()
    facts = get_facts()

    messages = []

    # Reminder based messages
    for reminder in reminders:
        messages.append(reminder)

    # Personalized greeting
    if "name" in facts:
        messages.append(f"Hey {facts['name']}, how is your day going?")

    # Random friendly prompts
    casual_prompts = [
        "How are you feeling today?",
        "Did anything interesting happen today?",
        "Is there something you would like to talk about?",
        "How has your day been so far?"
    ]

    messages.extend(casual_prompts)

    return random.choice(messages)