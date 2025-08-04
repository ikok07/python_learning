import random
import time

rand = random.random()
value = int((rand * time.time()) % 2)

if value:
    print("Heads")
else:
    print("Tails")