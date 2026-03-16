from datetime import datetime
from reminders.event_memory import get_events


def check_reminders():

    today = datetime.now().date()

    reminders = []

    for event in get_events():

        event_date = event["date"].date()

        if event_date == today:

            reminders.append(
                f"You mentioned earlier: '{event['event']}'. How did it go?"
            )

    return reminders