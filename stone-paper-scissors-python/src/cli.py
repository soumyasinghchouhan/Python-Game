"""
CLI implementation for Stone-Paper-Scissors.
Run: python src/cli.py
"""
from game import Scoreboard, random_choice
import sys

VALID = {"stone", "paper", "scissor"}

def prompt() -> str:
    print("\nChoose [stone|paper|scissor] or 'q' to quit: ", end="")
    return input().strip().lower()

def main():
    sb = Scoreboard()
    print("=== Stone · Paper · Scissors (CLI) ===")
    while True:
        user = prompt()
        if user in ("q", "quit", "exit"):
            break
        if user not in VALID:
            print("Invalid choice. Try again.")
            continue
        comp = random_choice()
        rr = sb.record(user, comp)
        print(f"You: {rr.player}  |  Computer: {rr.computer}  ->  {rr.result.upper()}")
        print(f"Score — You: {sb.player}, Computer: {sb.computer}, Draws: {sb.draws}")
    print("\nThanks for playing! Final score -> "
          f"You: {sb.player}, Computer: {sb.computer}, Draws: {sb.draws}")

if __name__ == "__main__":
    main()
