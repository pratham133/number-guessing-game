import random

# =====================================
# Constants
# =====================================

GAME_VERSION = "1.0"
SCREEN_WIDTH = 45

WELCOME_MESSAGE =""" 
Welcome to the Number Guessing Game!

Try to guess the secret number
within the given number of attempts.

Good Luck and Have Fun!
"""

EASY_ATTEMPTS = 15
MEDIUM_ATTEMPTS = 10
HARD_ATTEMPTS = 5

DEFAULT_MAX_ATTEMPTS = MEDIUM_ATTEMPTS

CURRENT_DIFFICULTY = "😎 Medium"
CURRENT_MAX_ATTEMPTS = DEFAULT_MAX_ATTEMPTS

MIN_NUMBER = 1
MAX_NUMBER = 100

# =====================================
# Helper Functions
# =====================================

def print_separator():
    print("=" * SCREEN_WIDTH)

def get_integer_input(prompt):
    while True:
        try:
            value = int(input(prompt))
            return value
        
        except ValueError:
            print("\n❌ Invalid input!")
            print("Please enter a whole number.")
            print("Example: 5\n")


def display_welcome():
    print_separator()
    print("🎲 Number Guessing Game".center(SCREEN_WIDTH))
    print(f"Version {GAME_VERSION}".center(SCREEN_WIDTH))
    print_separator()
    print(WELCOME_MESSAGE)

def display_menu():
    print_separator()
    print("MAIN MENU".center(SCREEN_WIDTH))
    print_separator()
    print("1. 🎮 Play Game".center(SCREEN_WIDTH))
    print("2. ⚙️ Select Difficulty".center(SCREEN_WIDTH))
    print("3. 📖 View Rules".center(SCREEN_WIDTH))
    print("4. ❌ Exit".center(SCREEN_WIDTH))
    print_separator()

def handle_menu_choice(choice):

    if choice == 1:
        while True:
            play_game()

            if not ask_replay():
                print("\n👋 Returning to Main Menu....\n")
                break

    elif choice == 2:
        select_difficulty()

    elif choice == 3:
        display_rules()

    elif choice == 4:
        print("\n👋 Thank you for playing!")
        print("See you again, Buddy!")

    else:
        print("\n❌ Invalid choice! Please enter a number between 1 and 4.")

# =====================================
# Game Functions
# =====================================

def play_game():
    print("\n🎮 Starting the game...")
    display_game_info()

    max_attempts = CURRENT_MAX_ATTEMPTS

    secret_number = random.randint(MIN_NUMBER, MAX_NUMBER)

    attempts = 0

    while True:
        attempts += 1

        print(f"\nAttempt {attempts}")

        guess = get_integer_input("Enter your guess: ")

        if guess == secret_number:
            print("\n🎉 Congratulations! You guessed the correct number!")
            break

        elif guess < secret_number:
            print("\n📉 Too Low! Try a higher number.")

        elif guess > secret_number:
            print("\n📈 Too High! Try a lower number.")

        if attempts >= max_attempts:
            print("\n💀 Game Over!")
            print(f"\nThe secret number was: {secret_number}")
            break

def ask_replay():
    replay = input("\nDo you want to play again? (Y/N): ")

    replay = replay.upper()

    if replay == "Y":
        return True
    
    return False

def select_difficulty():
    global CURRENT_DIFFICULTY, CURRENT_MAX_ATTEMPTS

    print_separator()
    print("SELECT DIFFICULTY".center(SCREEN_WIDTH))
    print_separator()

    print("1. 😊 Easy (15 Attempts)")
    print("2. 😎 Medium (10 Attempts)")
    print("3. 💀 Hard (5 Attempts)")
    print_separator()

    choice = get_integer_input("\nSelect difficulty: ")

    if  choice == 1:
        CURRENT_DIFFICULTY = "😊 Easy"
        CURRENT_MAX_ATTEMPTS = EASY_ATTEMPTS
        print("\n😊 Easy difficulty selected!")
    
    elif choice == 2:
        CURRENT_DIFFICULTY = "😎 Medium"
        CURRENT_MAX_ATTEMPTS = MEDIUM_ATTEMPTS
        print("\n😎 Medium difficulty selected!")

    elif choice == 3:
        CURRENT_DIFFICULTY = "💀 Hard"
        CURRENT_MAX_ATTEMPTS = HARD_ATTEMPTS
        print("\n💀 Hard difficulty selected!")

    else:
        print("\n❌ Invalid choice! Keeping current difficulty.")

def display_game_info():
    print_separator()
    print("GAME INFORMATION".center(SCREEN_WIDTH))
    print_separator()

    print(f"Difficulty : {CURRENT_DIFFICULTY}")
    print(f"Attempts   : {CURRENT_MAX_ATTEMPTS}")
    print(f"Range      : {MIN_NUMBER} - {MAX_NUMBER}")

    print_separator()

def display_rules():
    print_separator()
    print("GAME RULES".center(SCREEN_WIDTH))
    print_separator()

    print("🎯 Objective:")
    print("   Guess the secret number between 1 and 100.\n")

    print("⚙️ Difficulty Levels:")
    print(f"   😊 Easy   : {EASY_ATTEMPTS} Attempts")
    print(f"   😎 Medium : {MEDIUM_ATTEMPTS} Attempts")
    print(f"   💀 Hard   : {HARD_ATTEMPTS} Attempts\n")

    print("🏆 Winning:")
    print("   Guess the correct number before")
    print("   you run out of attempts.\n")

    print("💀 Losing:")
    print("   If all attempts are used,")
    print("   the game ends and the secret")
    print("   number is revealed.\n")

    print("🔁 Replay:")
    print("   After each game, you can choose")
    print("   to play again or return to the")
    print("   Main Menu.\n")

    print("🍀 Good Luck and Have Fun!")
    print_separator()

    input("\nPress Enter to return to the Main Menu...")

def main():
    display_welcome()

    while True:
        display_menu()

        choice = get_integer_input("\nEnter your choice: ")

        handle_menu_choice(choice)

        if choice == 4:
            break

if __name__ == "__main__":
    main()
