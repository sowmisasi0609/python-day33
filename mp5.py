import random

choices = ["rock", "paper", "scissors"]

print("=== Rock, Paper, Scissors Game ===")
print("Choose one: rock, paper, or scissors")

user_choice = input("Your choice: ").lower()

computer_choice = random.choice(choices)

print(f"\nYou chose: {user_choice}")
print(f"Computer chose: {computer_choice}\n")


if user_choice == computer_choice:
    print("It's a tie!")
elif (user_choice == "rock" and computer_choice == "scissors") or \
     (user_choice == "scissors" and computer_choice == "paper") or \
     (user_choice == "paper" and computer_choice == "rock"):
    print("You win!")
elif user_choice in choices:
    print("Computer wins!")
else:
    print("Invalid input!")

