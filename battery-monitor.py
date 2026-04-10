import psutil
import time
from winotify import Notification

LOW_BATTERY = 90
HIGH_BATTERY = 95

notified_low = False
notified_high = False

def notify(title, message):
    toast = Notification(app_id="Battery Monitor",
                         title=title,
                         msg=message,
                         duration="short")
    toast.show()

while True:
    battery = psutil.sensors_battery()

    if battery is None:
        print("No battery detected")
        break

    percent = battery.percent
    plugged = battery.power_plugged

    # 🔋 Plug in
    if percent <= LOW_BATTERY and not plugged:
        if not notified_low:
            notify("Battery Low ⚠️", f"{percent}% - Plug in charger!")
            notified_low = True
            notified_high = False

    # 🔌 Unplug
    elif percent >= HIGH_BATTERY and plugged:
        if not notified_high:
            notify("Battery Full ✅", f"{percent}% - Unplug charger!")
            notified_high = True
            notified_low = False

    # Reset
    if LOW_BATTERY < percent < HIGH_BATTERY:
        notified_low = False
        notified_high = False

    time.sleep(60)
