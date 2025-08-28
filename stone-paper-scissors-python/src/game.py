"""
Core game logic for Stone-Paper-Scissors.
Choices: "stone", "paper", "scissor".
"""
from dataclasses import dataclass, field
import random
from typing import Literal, Tuple, List

Choice = Literal["stone", "paper", "scissor"]
OUTCOMES = {
    ("stone", "scissor"): "win",
    ("scissor", "paper"): "win",
    ("paper", "stone"): "win",
    ("scissor", "stone"): "lose",
    ("paper", "scissor"): "lose",
    ("stone", "paper"): "lose",
}

def random_choice() -> Choice:
    return random.choice(["stone", "paper", "scissor"])

@dataclass
class RoundResult:
    player: Choice
    computer: Choice
    result: Literal["win", "lose", "draw"]

@dataclass
class Scoreboard:
    player: int = 0
    computer: int = 0
    draws: int = 0
    history: List[RoundResult] = field(default_factory=list)

    def record(self, player: Choice, computer: Choice) -> RoundResult:
        if player == computer:
            self.draws += 1
            rr = RoundResult(player, computer, "draw")
        else:
            outcome = OUTCOMES.get((player, computer), "lose")
            if outcome == "win":
                self.player += 1
            else:
                self.computer += 1
            rr = RoundResult(player, computer, outcome)
        self.history.append(rr)
        return rr

    def reset(self) -> None:
        self.player = self.computer = self.draws = 0
        self.history.clear()
