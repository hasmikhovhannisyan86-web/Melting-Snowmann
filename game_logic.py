import random
from ascii_art import STAGES

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def get_valid_input():
    """Prompts the user for a valid single letter input."""
    while True:
        guess = input("Guess a letter: ").lower()

        if len(guess) != 1:
            print("Please enter only one character!")
            continue

        if not guess.isalpha():
            print("Please enter a letter (a-z)!")
            continue

        return guess


def display_game_state(mistakes, secret_word, guessed_letters):
    """Displays the current stage and the secret word with underscores."""
    print("\n" + "="*40)
    print(STAGES[mistakes])

    # Display the word with underscores for unguessed letters
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word)

    if guessed_letters:
        print("Guessed letters:", ", ".join(sorted(guessed_letters)))
    print("="*40)


def play_game():
    secret_word = get_random_word()
    print("Welcome to Snowman Meltdown!")
    print("Secret word selected: " + secret_word)  # for testing, later remove this line

    mistakes = 0
    guessed_letters = []
    max_mistakes = len(STAGES) - 1

    # Game loop
    while mistakes < max_mistakes:
        display_game_state(mistakes, secret_word, guessed_letters)

        guess = get_valid_input()

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Good guess!")

            # Check if the player won
            all_guessed = True
            for letter in secret_word:
                if letter not in guessed_letters:
                    all_guessed = False
                    break

            if all_guessed:
                print("\n" + "="*40)
                print("Congratulations! You guessed the word:", secret_word)
                print("You saved the snowman!")
                print("="*40)
                break
        else:
            print("Wrong guess!")
            mistakes += 1

    # Check if player lost
    if mistakes == max_mistakes:
        display_game_state(mistakes, secret_word, guessed_letters)
        print("\n" + "="*40)
        print("Game Over! The snowman melted completely.")
        print("The word was:", secret_word)
        print("="*40)


def main():
    """Main function with replay option."""
    while True:
        play_game()

        while True:
            play_again = input("\nDo you want to play again? (yes/no): ").lower()
            if play_again in ['yes', 'y', 'no', 'n']:
                break
            print("Please enter 'yes' or 'no'!")

        if play_again in ['no', 'n']:
            print("Thanks for playing! Goodbye!")
            break
