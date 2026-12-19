import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game_image = [rock,paper,scissors]

user_choice = int(input('What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n: '))

if user_choice>=0 and user_choice <=2:
    print(game_image[user_choice])

print("computer choice:\n")

random_computer = random.randint(0,2)
print(game_image[random_computer])
if user_choice <0 or user_choice>=3:
    print("invalid choice .you lose")
elif user_choice == 0 and random_computer ==2:
    print("YOU WIN")
elif user_choice == 1 and random_computer==0:
    print("YOU WIN")
elif user_choice == 2 and random_computer==1:
    print("YOU WIN")
elif user_choice == random_computer:
    print("its a tie")
else:
    print("YOU LOSE")
