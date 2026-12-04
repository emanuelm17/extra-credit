import random


def play_round():
    secret = random.randint(1, 100)
    tries = 7

    print("\nI'm thinking of a number between 1 and 100.")

    for attempt in range(1, tries + 1):
        guess_text = input(f"Guess #{attempt} of {tries}: ")

        if not guess_text.isdigit():
            print("Please type a whole number.")
            continue

        guess = int(guess_text)

        if guess == secret:
            print(f"You got it in {attempt} tries!")
            return attempt
        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")

    print(f"Out of tries! The number was {secret}.")
    return None


def main():
    print("=== NUMBER GUESSING GAME ===")
    best = None

    while True:
        result = play_round()

        if result is not None and (best is None or result < best):
            best = result
        if best is not None:
            print(f"Your best score: {best} tries")

        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break


main()
