
import random

def main():
    secret = random.randint(1, 100)
    attempts = 0
    print("thinking of a number between 1 and 100. Can you guess it?")
    while True:
        try:
            guess = input("Enter your guess: ").strip()
            if not guess:
                print("Please enter a number.")
                continue
            num = int(guess)
            attempts += 1
            if num < 1 or num > 100:
                print("Out of bounds. Guess a number between 1 and 100.")
                continue
            if num < secret:
                print("Too low.")
            elif num > secret:
                print("Too high.")
            else:
                print(f"Correct! You guessed the number in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input. Please enter an integer between 1 and 100.")

if __name__ == "__main__":
    main()
