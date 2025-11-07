# 🎯 CLI Number Guessing Game

A fun and interactive command-line number guessing game where you try to guess a randomly generated number between 1 and 100!

This is a roadmap.sh project https://roadmap.sh/projects/number-guessing-game

## Features

- **Multiple Difficulty Levels**: Choose from Easy (10 chances), Medium (5 chances), or Hard (3 chances)
- **Smart Hints**: Get proximity hints to help you narrow down your guesses
- **Timer**: Track how long it takes you to guess the number
- **High Score Tracking**: Keep track of your best performance for each difficulty level
- **Multiple Rounds**: Play as many rounds as you want
- **Interactive Feedback**: Get clear feedback on whether your guess is too high or too low

## How to Play

1. Run the game:
   ```bash
   python main.py
   ```

2. Select your difficulty level (Easy, Medium, or Hard)
3. Start guessing numbers between 1 and 100
4. Use the hints to guide your next guess
5. Try to guess the number in as few attempts as possible!

## Game Rules

- The computer randomly selects a number between 1 and 100
- You have a limited number of chances based on the difficulty level
- After each guess, you'll get feedback on whether the number is higher or lower
- Type 'hint' during the game to get a proximity clue
- Your best scores are automatically saved and displayed

## Requirements

- Python 3.6 or higher
- No external dependencies required (uses only standard library)