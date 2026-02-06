import random

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]
# Snowman ASCII Art stages
STAGES = [
     # Stage 0: Full snowman
     """
      ___  
     /___\\ 
     (o o) 
     ( : ) 
     ( : ) 
     """,
     # Stage 1: Bottom part starts melting
     """
      ___  
     /___\\ 
     (o o) 
     ( : ) 
     """,
     # Stage 2: Only the head remains
     """
      ___  
     /___\\ 
     (o o) 
     """,
     # Stage 3: Snowman completely melted
     """
      ___  
     /___\\ 
     """
 ]

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def display_game_state(mistakes, secret_word, guessed_letters):
    """Displays the current stage and the secret word with underscores."""
    print(STAGES[mistakes])

    # Display the word with underscores for unguessed letters
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word)
    print()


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

        guess = input("Guess a letter: ").lower()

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
                print("Congratulations! You guessed the word:", secret_word)
                break
        else:
            print("Wrong guess!")
            mistakes += 1

    # Check if player lost
    if mistakes == max_mistakes:
        display_game_state(mistakes, secret_word, guessed_letters)
        print("Game Over! The snowman melted completely.")
        print("The word was:", secret_word)


if __name__ == "__main__":
    play_game()

