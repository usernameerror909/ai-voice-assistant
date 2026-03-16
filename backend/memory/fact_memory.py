import re

user_facts = {}


def extract_facts(message):

    message = message.lower()

    # Detect name
    name_match = re.search(r"my name is (\w+)", message)
    if name_match:
        user_facts["name"] = name_match.group(1)

    # Detect location
    location_match = re.search(r"i live in (\w+)", message)
    if location_match:
        user_facts["location"] = location_match.group(1)

    # Detect favourite things
    like_match = re.search(r"i like (\w+)", message)
    if like_match:
        user_facts["likes"] = like_match.group(1)


def get_facts():

    return user_facts