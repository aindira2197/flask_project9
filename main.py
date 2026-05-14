import random

secret = random.randint(1, 10)

while True:
    guess = int(input("Son kiriting: "))

    if guess == secret:
        print("Topdingiz")
        break

    elif guess > secret:
        print("Katta")

    else:
        print("Kichik")
