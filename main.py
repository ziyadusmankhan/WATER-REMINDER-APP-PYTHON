from pync import Notifier 
import time

while True:


    Notifier.notify(
        "Drink Water 💧",
        title="Reminder"
    )

    time.sleep(3600)
    