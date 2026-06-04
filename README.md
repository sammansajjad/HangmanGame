# 🪓 Hangman Game

A classic **Hangman** word-guessing game that runs in the terminal, built with Python. Guess the hidden word one letter at a time before you run out of attempts!

---

## 🚀 Features

- 🎲 Randomly picks a word each time you play
- 🔤 Displays the word with blanks (`_`) for unguessed letters
- ❤️ Tracks remaining attempts (6 lives)
- 🔁 Warns you if you guess the same letter twice
- 🏆 Congratulates you on a win, reveals the word on a loss

---

## 📁 Project Structure

```
Hangman/
└── Hanging_Game.py   # Main Python script
```

---

## 🛠️ How to Run

### Requirements
- Python 3.x installed

### Steps

1. **Download** the file
2. Open a terminal in the project folder
3. Run:

```bash
python Hanging_Game.py
```

---

## 🎮 Sample Gameplay

```
----- WELCOME TO THE HANGMAN GAME -----

Word: _ _ _ _ _ _
Attempts Left: 6
Enter a letter: p

Word: p _ _ _ _ _
Attempts Left: 6
Enter a letter: z
WRONG GUESS!

Word: p _ _ _ _ _
Attempts Left: 5
Enter a letter: y

Word: p y _ _ _ _
Attempts Left: 5
...

Congratulations! You guessed the word: python
```

---

## 🧠 How It Works

A word is randomly selected from a built-in list:

```python
words = ["apple", "python", "computer", "insurance", "astronaut"]
word = random.choice(words)
```

Each round, the word is displayed with guessed letters revealed and unguessed ones shown as `_`:

```python
for letter in word:
    if letter in guessedLetters:
        displayWord += letter + " "
    else:
        displayWord += "_ "
```

A wrong guess costs one attempt. The game ends when:
- ✅ All letters are guessed correctly → **You win**
- ❌ Attempts reach 0 → **Game over**

---

## ⚙️ Technologies Used

| Technology | Purpose                  |
|------------|--------------------------|
| Python 3   | Game logic               |
| `random`   | Random word selection    |

---

## 🔮 Possible Improvements

- Add a **visual hangman drawing** that updates with each wrong guess
- Expand the **word list** or load words from a file
- Add **difficulty levels** (easy / medium / hard) with more or fewer attempts
- Show **already guessed letters** on screen each round
- Add a **play again** option without restarting the script
- Track **win/loss score** across multiple rounds

---

## 📄 License

This project is open source and free to use for learning purposes.
