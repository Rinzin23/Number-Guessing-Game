import random

def play_game():
    number = random.randint(1, 100)
    guess = 0
    attempts = 0

    while guess != number:
        guess = int(input("GUESS A NUMBER BETWEEN 1 TO 100: "))
        attempts += 1

        if guess > number:
            print("Lower")
        elif guess < number:
            print("Higher")
        else:
            print(f"Correct!! You won in {attempts} attempts")

def main():
    while True:
        play_game()

        again = input("Do you want to play again? (y/n): ").lower()
        if again != "y":
            print("Thanks for playing!")
            break

main()