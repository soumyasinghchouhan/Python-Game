from src.game import Scoreboard

def test_basic_flow():
    sb = Scoreboard()
    sb.record("stone", "scissor")
    sb.record("stone", "paper")
    sb.record("paper", "paper")
    assert sb.player == 1
    assert sb.computer == 1
    assert sb.draws == 1
