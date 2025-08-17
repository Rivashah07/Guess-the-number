import random
import csv
from datetime import datetime

def ask_int(prompt: str, low: int, high: int) -> int:
    """Keep asking until the user gives an integer in [low, high]."""
    while True:
        try:
            val = int(input(prompt))
            if low <= val <= high:
                return val
            print(f"Please type a number between {low} and {high}.")
        except ValueError:
            print("That's not a number. Try again.")

def play_once(low: int = 1, high: int = 100) -> dict:
    """Play one game and return a dict with the results."""
    secret = random.randint(low, high)
    attempts = 0
    guesses = []

    print("🎯 Number Guessing Game")
    print(f"I'm thinking of a number between {low} and {high}.")

    while True:
        guess = ask_int("Enter your guess: ", low, high)
        attempts += 1
        guesses.append(guess)

        if guess < secret:
            print("Too low! 📉")
        elif guess > secret:
            print("Too high! 📈")
        else:
            print(f"✅ Correct in {attempts} tries!")
            break

    return {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "low": low,
        "high": high,
        "secret": secret,
        "attempts": attempts,
        "guesses": ";".join(map(str, guesses)),
    }

def save_result(row: dict, path: str = "guess_logs.csv") -> None:
    """Append one game’s results to a CSV file (creates it if needed)."""
    fieldnames = ["timestamp", "low", "high", "secret", "attempts", "guesses"]
    try:
        # if file exists, append without header; else write header
        write_header = False
        try:
            open(path, "r").close()
        except FileNotFoundError:
            write_header = True

        with open(path, "a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            if write_header:
                writer.writeheader()
            writer.writerow(row)
        print(f"📝 Saved to {path}")
    except OSError as e:
        print("Could not save log:", e)

if __name__ == "__main__":
    result = play_once()
    save_result(result)
