import random

def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)


def get_result(user, computer):
    if user == computer:
        return "draw"
    elif user == "rock":
        if computer == "scissors":
            return "win"
        else:
            return "lose"
    elif user == "paper":
        if computer == "rock":
            return "win"
        else:
            return "lose"
    elif user == "scissors":
        if computer == "paper":
            return "win"
        else:
            return "lose"


def print_rules():
    print("RULES:")
    print("Rock beats Scissors")
    print("Scissors beats Paper")
    print("Paper beats Rock")
    print("----------------------")


def main():
    user_score = 0
    computer_score = 0

    print("WELCOME TO ROCK PAPER SCISSORS GAME")
    print_rules()

    total_rounds = 8

    for round_number in range(1, total_rounds + 1):

        print("\nRound:", round_number)
        user_choice = input("Enter rock / paper / scissors: ").lower()

        if user_choice not in ["rock", "paper", "scissors"]:
            print("Invalid input! Try again.")
            continue

        computer_choice = get_computer_choice()

        print("You chose:", user_choice)
        print("Computer chose:", computer_choice)

        result = get_result(user_choice, computer_choice)

        if result == "win":
            print("You win this round!")
            user_score += 1
        elif result == "lose":
            print("Computer wins this round!")
            computer_score += 1
        else:
            print("This round is a draw!")

        print("Score -> You:", user_score, " Computer:", computer_score)

    print("\nFINAL SCORE")
    print("You:", user_score)
    print("Computer:", computer_score)

    if user_score > computer_score:
        print("You are the final winner!")
    elif computer_score > user_score:
        print("Computer is the final winner!")
    else:
        print("Match draw!")

    print("Game Over")


if __name__ == "__main__":
    main()
