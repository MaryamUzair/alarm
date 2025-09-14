from datetime import datetime
import time

now_time = datetime.now()

print(now_time)

alarm = input("Enter the time of alarm to be set in 12 hour format-HH:MM:SS:(AM/PM)\n")

hour = alarm[0:2]
minu = alarm[3:5]
seconds = alarm[6:8]
period = alarm[9:11]



print("h", hour)
print("m", minu)
print("s", seconds)

print("alarm set")

while True:
    t =  datetime.now()
    h = t.strftime("%I")
    m = t.strftime("%M")
    s = t.strftime("%S")
    p = t.strftime("%p")
    print(f"Current time: {h}:{m}:{s}:{p}")
    time.sleep(1)

    if h== hour and m == minu and s==seconds and p==period:
        print("ALARM IS SET OFF DO YOUR TASK")