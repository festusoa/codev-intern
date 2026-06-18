import random

def guess_the_number():
    right_number = random.randint(1, 15)
    attempts = 0
    
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 15.")
    print("You've got 3 attempts to guess the number. Good luck!")

    while True:
        try:
            guess = input("Enter your guess: ")
            
            guess = int(guess)
            attempts += 1
            if attempts > 3:
                print(f"Sorry, you've used all 3 attempts! The secret number was {right_number}.")
                break
            if guess < 1 or guess > 15:
                print("Please guess a number within the range of 1 to 15.")
            elif guess < right_number:
                print("Too low! Try again.")
            elif guess > right_number:
                print("Too high! Try again.")
            else:
                print(f"Congratulations! You found the number {right_number} in {attempts} attempts.")
                break
                
        except ValueError:
            print("Invalid input! Please enter a valid number.")


if __name__ == "__main__":
    guess_the_number()