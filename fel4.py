import random

# Simulate throwing two dice
dice1 = random.randint(1, 6)
dice2 = random.randint(1, 6)

print(f"Dice 1: {dice1}")
print(f"Dice 2: {dice2}")
print(f"Sum: {dice1 + dice2}")

total = dice1 + dice2
if total < 6:
    print("Kicsi dobás")
elif total >= 6 and total <= 9:
    print("Közepes dobás")
else:
    print("Nagy dobás")


