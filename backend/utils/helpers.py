import datetime


def current_time():
    return datetime.datetime.now().strftime("%H:%M:%S")


def current_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")


def format_message(role, content):
    return f"{role}: {content}"