# datetime_utils.py
# Fetches current system date and time using Python's datetime module (FR-03, FR-04)

from datetime import datetime


def get_current_date():
    today = datetime.now()
    date_str = today.strftime("%d %B %Y (%A)")
    return f"Today's date is {date_str}."


def get_current_time():
    now = datetime.now()
    # lstrip("0") removes leading zero like 03:45 PM -> 3:45 PM
    time_str = now.strftime("%I:%M %p").lstrip("0")
    return f"It's currently {time_str}."
