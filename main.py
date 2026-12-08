import time
from plyer import notification

def water_reminder():
    while True:
        notification.notify(
            title="Water Reminder",
            message="Time to drink water! Stay hydrated.",
            timeout=10
        )
        time.sleep(36000)  # Remind every hour


water_reminder()