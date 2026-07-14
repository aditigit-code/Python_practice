import random

choices = ["rock", "paper", "scissors"]
abbreviations = {"r": "rock", "p": "paper", "s": "scissors"}

player_score = 0
computer_score = 0

print("Rock Paper Scissors")
print("Type 'quit' to exit the game.")

while True:
    player_choice = input("Enter your move (rock/paper/scissors or r/p/s): ").strip().lower()

    if player_choice == "quit":
        print("\nFinal score:")
        print(f"Player: {player_score}")
        print(f"Computer: {computer_score}")
        break

    if player_choice in abbreviations:
        player_choice = abbreviations[player_choice]

    if player_choice not in choices:
        print("Invalid choice. Please enter rock, paper, scissors, or r/p/s.")
        continue

    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    if player_choice == computer_choice:
        print("It's a tie!")
    elif (
        (player_choice == "rock" and computer_choice == "scissors") or
        (player_choice == "paper" and computer_choice == "rock") or
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        player_score += 1
        print("You win this round!")
    else:
        computer_score += 1
        print("Computer wins this round!")

    print(f"Score - Player: {player_score} | Computer: {computer_score}")
    print()

