
# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build the classic Hangman game using Python strings, loops, conditionals, and user input. By the end of this assignment, you will create a playable word-guessing game that tracks progress and attempts.

## 📝 Tasks

### 🛠️	Set Up the Hangman Game

#### Description
Create the core game setup by defining a list of possible words, selecting one word at random, and preparing the game state for the player.

#### Requirements
Completed program should:

- Define a predefined list of possible secret words.
- Randomly choose one word from the list at the start of each game.
- Initialize the hidden-word display using underscores (for example: `_ _ _ _`).


### 🛠️	Implement the Guessing Loop

#### Description
Build the main game loop that accepts letter guesses, updates the displayed progress, tracks incorrect attempts, and ends the game with a clear result message.

#### Requirements
Completed program should:

- Accept one letter guess from the player each turn.
- Reveal correctly guessed letters in all matching positions.
- Decrease remaining attempts for incorrect guesses and display attempts left.
- End the game when the full word is guessed or attempts reach zero.
- Display a win message if the player guesses the word, or a lose message showing the correct word.
