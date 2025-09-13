#Write a program to generate a random integer and match it with the input given by the user?
"""import random
play = True
num = str(random.randint(0,9))
print("I will generate a number from 0 to 9, and you have to guess the number one digit at a time.")
print("The game ends when you get 1 hero!")
while play:
    guess = input("Give me your best guess!\n")
    if num == guess:
        print("You win the game")
        print("The number was", num)
        break
    else:
        print("Your guess isn't quite right, please try again.\n")
#Create a program to play rock, paper, and scissors. Use a random module to select from the given options Check whether the random guess matches the user’s answer
import random

while True:
    user_action = input("Enter a choice (rock, paper, scissors): ")
    possible_actions = ["rock", "paper", "scissors"]
    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {user_action}, computer chose {computer_action}.\n")
    if user_action == computer_action:
        print(f"Both players selected {user_action}. It's a tie!")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif user_action == "paper":
        if computer_action == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cut paper! You lose.")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("Scissors cut paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")   
    play_again = input("Play again? (y/n):")
    if play_again != "y":
        break"""
#Write a program to understand the different functions of the math module.
import math
print('The Floor and Ceiling value of 23.56 are: ' + str(math.ceil(23.56)) + ', ' + str(math.floor(23.56)))
x = 10
y = -15
print('The value of x afer copying the sign from is: ' + str(math.copysign(x,y)))
print('Abosulte value of -96 and 56 are: ' + str(math.fabs(-96)) + ', ' + str(math.fabs(56)))
print('The GCD of 24 and 56 are: ' + str(math.gcd(24,56)))
