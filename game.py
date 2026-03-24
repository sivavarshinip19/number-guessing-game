import random
import time

def choose_difficulty():
    print("\nChoose difficulty: easy / medium / hard")
    level = input("Enter level: ").lower()

    if level == "easy":
        return 50, 10
    elif level == "medium":
        return 100, 7
    elif level == "hard":
        return 200, 5
    else:
        print("Invalid choice! Defaulting to medium.")
        return 100, 7


def play_game():
    max_num, max_attempts = choose_difficulty()
    secret_number = random.randint(1, max_num)
    attempts = 0

    print(f"\n🎯 Guess a number between 1 and {max_num}")

    start_time = time.time()

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except:
            print("❌ Invalid input. Enter a number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low 📉")
        elif guess > secret_number:
            print("Too high 📈")
        else:
            end_time = time.time()
            time_taken = round(end_time - start_time, 2)

            print(f"\n🎉 Correct! You guessed it in {attempts} attempts")
            print(f"⏱ Time taken: {time_taken} seconds")
            return attempts

    print(f"\n😢 You lost! The number was {secret_number}")
    return None


def main():
    print("🎮 Welcome to Advanced Number Guessing Game")

    best_score = None

    while True:
        score = play_game()

        if score:
            if best_score is None or score < best_score:
                best_score = score
                print("🏆 New Best Score!")

        print(f"⭐ Best Score: {best_score if best_score else 'No wins yet'}")

        again = input("\nPlay again? (yes/no): ").lower()
        if again != "yes":
            print("👋 Thanks for playing!")
            break


if __name__ == "__main__":
    main()