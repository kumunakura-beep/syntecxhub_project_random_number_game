# 🎮 Number Guessing Game (Python CLI)

A fun command-line number guessing game built with Python.
The program randomly selects a number, and the player must guess it with hints provided after each attempt.

---

## 🚀 Features

* 🎯 Random number generation
* 📊 Difficulty levels (Easy, Medium, Hard)
* 📉 Higher / Lower hints
* 🔢 Attempt counter
* 🏆 Best score tracking (lowest attempts)
* 🔄 Replay option
* ✅ Input validation

---

## 🛠️ Technologies Used

* Python 3
* Built-in `random` module
* Command Line Interface (CLI)

---

## 📂 Project Structure

```id="p7w8hf"
number_guessing_game.py   # Main game file
README.md                 # Documentation
```

---

## ▶️ How to Run

1. Clone the repository:

```id="w4k27z"
git clone https://github.com/kumunakura-beep/syntecxhub_project_random_number_game.git
```

2. Navigate into the project folder:

```id="5n4l2r"
cd number-guessing-game
```

3. Run the game:

```id="pxgrqv"
python number_guessing_game.py
```

---

## 🎯 Gameplay Instructions

1. Choose a difficulty level:

   * Easy → Range 1–10
   * Medium → Range 1–50
   * Hard → Range 1–100

2. Enter your guesses

3. Follow hints:

   * 📉 Too low
   * 📈 Too high

4. Keep guessing until correct

5. Try to beat your best score!

---

## 💡 Example Output

```id="k4e9g7"
Select Difficulty Level:
1. Easy (1 - 10)
2. Medium (1 - 50)
3. Hard (1 - 100)

Enter choice (1/2/3): 2

I have chosen a number between 1 and 50.
Enter your guess: 25
📈 Too high!

Enter your guess: 10
📉 Too low!

Enter your guess: 18
🎉 Correct! You guessed it in 3 attempts.
🏆 New best score!
```

---

## ⚠️ Error Handling

* Handles invalid (non-numeric) input
* Prevents crashes using try/except
* Provides clear user feedback

---

## 📌 Future Improvements

* ⏳ Limit number of attempts
* 💾 Save best score to a file
* 🎨 Build a GUI version
* 🔊 Add sound effects
* 🌐 Multiplayer mode

---

## 🤝 Contributing

Contributions are welcome!
Fork the repository and submit a pull request.

---

## 📄 License

This project is open-source and free to use.

---

## 👨‍💻 Author

Your Name
GitHub: https://github.com/kumunakura-beep/syntecxhub_project_random_number_game

---
