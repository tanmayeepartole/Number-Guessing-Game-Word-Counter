# Project 02: Number Guessing Game & Word Counter
import random
from pathlib import Path

def number_guessing_game():
    secret = random.randint(1, 100)
    attempts = 0
    print("\nI selected a number from 1 to 100.")

    while True:
        try:
            guess = int(input("Your guess: "))
            if not 1 <= guess <= 100:
                print("Enter a number between 1 and 100.")
                continue
        except ValueError:
            print("Please enter a whole number.")
            continue

        attempts += 1
        if guess < secret:
            print("Too low. Try again!")
        elif guess > secret:
            print("Too high. Try again!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break

def word_counter():
    filename = input("Enter text file name (example: sample.txt): ").strip()
    path = Path(filename)

    try:
        text = path.read_text(encoding="utf-8")
        words = text.split()
        print("\nFile:", path.name)
        print("Words:", len(words))
        print("Characters (including spaces):", len(text))
        print("Lines:", len(text.splitlines()))
    except FileNotFoundError:
        print("File not found. Keep the text file in the same folder or enter its full path.")
    except OSError as error:
        print("Could not read the file:", error)

def main():
    while True:
        print("\n--- Number Game & Word Counter ---")
        print("1. Play number guessing game")
        print("2. Count words in a text file")
        print("3. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            word_counter()
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
