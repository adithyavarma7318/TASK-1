import random

# List of 5 predefined words
words = ["apple", "tiger", "mouse", "water", "train"]

# Randomly choose a word
secret_word = random.choice(words)
guessed = ["_"] * len(secret_word)  # To show correct guesses
attempts = 6  # Maximum wrong guesses
used_letters = []  # To track letters already tried

print("===== HANGMAN GAME =====")
print("Guess the word!\n")

while attempts > 0 and "_" in guessed:
    print("Word:", " ".join(guessed))
    print("Wrong attempts left:", attempts)
    print("Used letters:", used_letters)
    
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.\n")
        continue

    if guess in used_letters:
        print("You already tried that letter!\n")
        continue
    
    used_letters.append(guess)

    # Check if guess is correct
    if guess in secret_word:
        print("Good guess!\n")
        for i in range(len(secret_word)):
            if secret_word[i] == guess:
                guessed[i] = guess
    else:
        print("Wrong guess!\n")
        attempts -= 1

# Game result
if "_" not in guessed:
    print("🎉 You won! The word was:", secret_word)
else:
    print("❌ You lost! The word was:", secret_word)
