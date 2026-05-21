# Rock Paper Scissors Game

import random

# List of game choices
game_choices = ["rock", "paper", "scissors"]

# Game loop
while True:

    # User enters choice
    user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

    # Check for valid input
    if user_choice not in game_choices:
        print("Invalid choice! Try again.")
        continue

    # Computer random choice
    computer_choice = random.choice(game_choices)

    # Show computer choice
    print("Computer chose:", computer_choice)

    # Check winner
    if user_choice == computer_choice:
        print("It's a tie!")

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("You win!")

    else:
        print("Computer wins!")

    # Ask to play again
    play_again = input("Play again? (yes/no): ").lower()

    # End game
    if play_again != "yes":
        print("Thanks for playing!")
        break