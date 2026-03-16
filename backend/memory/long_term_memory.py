user_memory = {}


def store_fact(key, value):

    user_memory[key] = value


def get_fact(key):

    return user_memory.get(key)


def get_all_facts():

    return user_memory