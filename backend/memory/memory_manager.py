from memory.short_term_memory import add_message, get_recent_messages
from memory.long_term_memory import store_fact, get_all_facts


def update_conversation(role, message):

    add_message(role, message)


def get_conversation_context():

    return get_recent_messages()


def remember_user_fact(key, value):

    store_fact(key, value)


def get_user_memory():

    return get_all_facts()