import re
from datetime import datetime, timedelta

events = []


def extract_event(message):

    message = message.lower()

    if "tomorrow" in message:

        event_date = datetime.now() + timedelta(days=1)

        events.append({
            "event": message,
            "date": event_date
        })


def get_events():

    return events