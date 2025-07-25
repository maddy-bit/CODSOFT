import random
import time

def welcome_screen():
    print("===================================")
    print("     Welcome to Rock Paper Scissors!")
    print("===================================")
    print("Instructions:")
    print("Choose one of the following: rock, paper, or scissors.")
    print("Type 'quit' anytime to exit the game.\n")

def get_user_choice():
    choice = input("Your move (rock/paper/scissors): ").strip().lower()
    while choice not in ['rock', 'paper', 'scissors', 'quit']:
        print("Oops! Invalid input.")
        choice = input("Please enter rock, paper, scissors, or quit: ").strip().lower()
    return choice

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def decide_winner(player, computer):
    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"

def show_result(player, computer, winner):
    print(f"\nYou chose: {player}")
    print(f"Computer chose: {computer}")
    time.sleep(0.5)
    if winner == "tie":
        print("It's a tie!")
    elif winner == "user":
        print("You win this round! 🎉")
    else:
        print("Computer wins this round 😅")

def play_game():
    user_score = 0
    comp_score = 0
    round_number = 1

    welcome_screen()

    while True:
        print(f"\n--- Round {round_number} ---")
        user_move = get_user_choice()
        if user_move == 'quit':
            print("\nThanks for playing!")
            break

        comp_move = get_computer_choice()
        winner = decide_winner(user_move, comp_move)

        if winner == "user":
            user_score += 1
        elif winner == "computer":
            comp_score += 1

        show_result(user_move, comp_move, winner)

        print(f"Score -> You: {user_score} | Computer: {comp_score}")

        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again != 'y':
            print("\nFinal Score:")
            print(f"You: {user_score} | Computer: {comp_score}")
            print("See you next time!")
            break
        round_number += 1

if __name__ == "__main__":
    play_game()
