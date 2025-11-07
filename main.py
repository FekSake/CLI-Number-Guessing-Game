import random
import time
import json
import os

class NumberGuessingGame:
    def __init__(self):
        self.target_number = 0
        self.attempts = 0
        self.max_attempts = 0
        self.difficulty_levels = {
            1: {"name": "Easy", "chances": 10},
            2: {"name": "Medium", "chances": 5},
            3: {"name": "Hard", "chances": 3}
        }
        self.high_scores_file = "high_scores.json"
        self.high_scores = self.loanHighScores()
        
    def loanHighScores(self):
        if os.path.exists(self.high_scores_file):
            try:
                with open(self.high_scores_file, 'r') as f:
                    return json.load(f)
            except:
                return {"Easy": None, "Medium": None, "Hard": None}
        return {"Easy": None, "Medium": None, "Hard": None}
    
    def saveHighScores(self):
        try:
            with open(self.high_scores_file, 'w') as f:
                json.dump(self.high_scores, f, indent=2)
        except:
            pass
    
    def displayWelcome(self):
        print("=" * 50)
        print("Welcome to the Number Guessing Game!")
        print("=" * 50)
        print("Rules:")
        print("I'm thinking of a number between 1 and 100")
        print("Choose your difficulty level for different chances")
        print("I'll tell you if your guess is too high or too low")
        print("Try to guess the number in as few attempts as possible!")
        print("=" * 50) 
   
    def selectDifficulty(self):
        print("\nPlease select the difficulty level:")
        for key, value in self.difficulty_levels.items():
            high_score = self.high_scores.get(value["name"])
            score_text = f" (Best: {high_score} attempts)" if high_score else ""
            print(f"{key}. {value['name']} ({value['chances']} chances){score_text}")
        
        while True:
            try:
                choice = int(input("\nEnter your choice (1-3): "))
                if choice in self.difficulty_levels:
                    selected = self.difficulty_levels[choice]
                    self.max_attempts = selected["chances"]
                    print(f"\nGreat! You have selected the {selected['name']} difficulty level.")
                    print(f"You have {self.max_attempts} chances to guess the correct number.")
                    return selected["name"]
                else:
                    print("Please enter a valid choice (1, 2, or 3)")
            except ValueError:
                print("Please enter a valid number")
    
    def getHint(self, guess):
        difference = abs(self.target_number - guess)
        if difference <= 5:
            return "🔥 Very close!"
        elif difference <= 15:
            return "🌡️ Getting warmer!"
        elif difference <= 30:
            return "❄️ Getting colder"
        else:
            return "🧊 Very far!"
    
    def playRound(self, difficulty_name):
        self.target_number = random.randint(1, 100)
        self.attempts = 0
        start_time = time.time()
        
        print(f"\nLet's start the game!")
        print("Hint: Type 'hint' for a clue about how close you are!")
        
        while self.attempts < self.max_attempts:
            try:
                user_input = input(f"\nEnter your guess (Attempt {self.attempts + 1}/{self.max_attempts}): ").strip().lower()
                
                if user_input == 'hint':
                    if self.attempts > 0:
                        print(f"Hint: {self.getHint(self.last_guess)}")
                    else:
                        print("Make your first guess to get a hint!")
                    continue
                
                guess = int(user_input)
                if guess < 1 or guess > 100:
                    print("Please enter a number between 1 and 100")
                    continue
                
                self.attempts += 1
                self.last_guess = guess
                
                if guess == self.target_number:
                    end_time = time.time()
                    time_taken = round(end_time - start_time, 2)
                    
                    print(f"\nCongratulations! You guessed the correct number in {self.attempts} attempts!")
                    print(f"Time taken: {time_taken} seconds")
                    
                    # Update high score
                    current_best = self.high_scores.get(difficulty_name)
                    if current_best is None or self.attempts < current_best:
                        self.high_scores[difficulty_name] = self.attempts
                        self.saveHighScores()
                        print(f"New high score for {difficulty_name} difficulty!")
                    
                    return True
                
                elif guess < self.target_number:
                    remaining = self.max_attempts - self.attempts
                    print(f"Incorrect! The number is greater than {guess}.")
                    if remaining > 0:
                        print(f"You have {remaining} attempts remaining.")
                        print(f"Hint: {self.getHint(guess)}")
                
                else:
                    remaining = self.max_attempts - self.attempts
                    print(f"Incorrect! The number is less than {guess}.")
                    if remaining > 0:
                        print(f"You have {remaining} attempts remaining.")
                        print(f"Hint: {self.getHint(guess)}")
                        
            except ValueError:
                print("Please enter a valid number or 'hint'")
        
        print(f"\nGame Over! You've run out of attempts.")
        print(f"The correct number was: {self.target_number}")
        return False    
    
    def displayStatistics(self):
        print("\nHigh Scores:")
        print("-" * 30)
        for difficulty, score in self.high_scores.items():
            if score:
                print(f"{difficulty}: {score} attempts")
            else:
                print(f"{difficulty}: No record yet")
    
    def playAgain(self):
        while True:
            choice = input("\nWould you like to play again? (y/n): ").strip().lower()
            if choice in ['y', 'yes']:
                return True
            elif choice in ['n', 'no']:
                return False
            else:
                print("Please enter 'y' for yes or 'n' for no")
    
    def run(self):
        """Main game loop"""
        self.displayWelcome()
        
        while True:
            difficulty_name = self.selectDifficulty()
            won = self.playRound(difficulty_name)
            
            self.displayStatistics()
            
            if not self.playAgain():
                print("\nThanks for playing the Number Guessing Game!")
                break

if __name__ == "__main__":
    game = NumberGuessingGame()
    game.run()