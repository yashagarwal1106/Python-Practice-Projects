import random,art
from mimetypes import guess_type


hard_level = 5
easy_level = 10
normal_level = 7


def check_answer(user_guess, actual_answer, lives):
    if user_guess > actual_answer:
        print("Too High")
        return lives - 1
    elif user_guess < actual_answer:
        print("Too Low")
        return lives - 1
    else:
        print(f"You got it! The answer was {actual_answer}")

def set_difficulty():
    level = input("Choose a difficulty. Type 'easy','normal','hard': ").lower()
    if level == "easy":
        return easy_level
    elif level == "normal":
        return normal_level
    elif level == "hard":
        return hard_level
    else:
        return normal_level


def game():
    print(art.logo)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100")
    answer = random.randint(1,100)


    lives =set_difficulty()


    guess = 0
    while guess != answer:
        print(f"You have {lives} Lives Remain")
        guess = int(input("Make a guess: "))
        lives = check_answer(guess,answer,lives)
        if lives == 0:
            print("You have 0 lives,You lost the game")
            print(f"The Answer is: {answer}")
            choice = input("You want to play again 'y' or 'n': ").lower()
            if choice == "y":
                print("\n" * 30)
                game()
            return
        elif guess != answer:
            print("Guess again.")

    choice = input("You want to play again 'y' or 'n': ").lower()
    if choice == "y":
        print("\n"*30)
        game()
game()

