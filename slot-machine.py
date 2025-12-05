import threading
from playsound import playsound
import random
import time
pay_line = []
n = "\u2B50\U0001F340\U0001F352\U0001F34B\U0001F347\U0001F514\U0001F353"


def slot_machine():
    playsound("assets/sounds/slot.mp3")
print("\n\n")
thread = threading.Thread(target=slot_machine)
thread.start()

for i in range(3):
    pay_line.append(random.choice(n))

time.sleep(0.8)
for i in pay_line:
    print(i, end=" ", flush=True)
    time.sleep(0.8)


print("\n\n")
if pay_line[0] != pay_line[1] != pay_line[2]:
    playsound("assets/sounds/jackpot.mp3")