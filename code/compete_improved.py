"""
Play the improved player (o) against the provided minimax opponent (x).
"""
import gomoku as gm
from compete import compete
from policies import Minimax
from policies.submission_improved import SubmissionImproved

if __name__ == "__main__":
    policies = {gm.MAX: Minimax(15, 5), gm.MIN: SubmissionImproved(15, 5)}
    score, runtimes = compete(15, 5, policies)
    print(f"Final score: {score}")
    print(f"Runtimes: max={runtimes[gm.MAX]}, min={runtimes[gm.MIN]}")
