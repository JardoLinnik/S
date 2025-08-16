import time
from datetime import datetime, date
from config import TIMEZONE, RUN_HOUR, RUN_MINUTE
from tasks import create_empty_schedules, send_reminders, close_and_assign_defaults


def worker_loop():
    year = date.today().year
    schedule_dates = {
        date(year, 11, 1): create_empty_schedules,
        date(year, 11, 8): send_reminders,
        date(year, 11, 15): close_and_assign_defaults
    }

    already_done = set()

    while True:
        now = datetime.now(TIMEZONE)
        today = now.date()

        if (now.hour == RUN_HOUR and now.minute == RUN_MINUTE
                and today in schedule_dates
                and today not in already_done):

            schedule_dates[today]()  
            already_done.add(today)

        time.sleep(60)  
