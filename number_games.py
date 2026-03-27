import random

def choose_difficulty():
    print("\nSelect Difficulty Level:")
    print("1. Easy (1 - 10)")
    print("2. Medium (1 - 50)")
    print("3. Hard (1 - 100)")

    while True:
        choice = input("Enter choice (1/2/3): ")
        if choice == "1":
            return 10
        elif choice == "2":
            return 50
        elif choice == "3":
            return 100
        else:
            print("Invalid choice! Try again.")

def play_game(best_score):
    max_range = choose_difficulty()
    secret_number = random.randint(1, max_range)
    attempts = 0

    print(f"\nI have chosen a number between 1 and {max_range}. Try to guess it!")

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("📉 Too low! Try again.")
            elif guess > secret_number:
                print("📈 Too high! Try again.")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")

                if best_score is None or attempts < best_score:
                    best_score = attempts
                    print("🏆 New best score!")

                return best_score

        except ValueError:
            print("Invalid input! Please enter a number.")

def main():
    best_score = None

    while True:
        best_score = play_game(best_score)

        print("\nDo you want to play again?")
        choice = input("Enter 'y' to continue or any key to exit: ").lower()

        if choice != 'y':
            print("\nThanks for playing! 👋")
            if best_score:
                print(f"🏅 Your best score: {best_score} attempts")
            break

if __name__ == "__main__":
    main()