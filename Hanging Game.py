import random

words = ["apple", "python", "computer", "insurance", "astronaut"]
word = random.choice(words)

guessedLetters = []
attempts = 6

print("----- WELCOME TO THE HANGMAN GAME -----")

while attempts > 0:
    displayWord = ""

    for letter in word:
        if letter in guessedLetters:
            displayWord += letter + " "
        else:
            displayWord += "_ "

    print("\nWord:", displayWord)
    print("Attempts Left:", attempts)

    if "_" not in displayWord:
        print("Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessedLetters:
        print("You already guessed that letter.")
        continue

    guessedLetters.append(guess)

    if guess not in word:
        attempts -= 1
        print("WRONG GUESS!")

if attempts == 0:
    print("Game Over! The word was:", word)