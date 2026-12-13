"""
An improved version of the player in submission.py, which is left as it was.
Only two things change: how a simulation is scored, and which moves the search considers.
"""
import random

from policies.submission import MCTS, MCTSNode, Submission, MIN, MAX


class ImprovedMCTS(MCTS):
    def candidate_actions(self, state):
        """
        Empty cells touching an existing stone, so the search rounds are spent on moves that matter
        :param state: Current state of the game board
        :return: List of (row, col), or every valid action if the board has no stones yet
        """
        stones = state.board[MIN] + state.board[MAX]
        near = {(r + dr, c + dc) for r, c in zip(*stones.nonzero()) for dr in (-1, 0, 1) for dc in (-1, 0, 1)}
        actions = state.valid_actions()
        return [action for action in actions if action in near] or actions

    def expand(self, node):
        """
        Same as MCTS.expand, limited to the candidate actions
        """
        actions = self.candidate_actions(node.state)
        for action in actions:
            if action not in node.children:
                new_node = MCTSNode(node.state.perform(action), node)
                node.children[action] = new_node

                if len(actions) == len(node.children):
                    node.is_fully_expanded = True

                return new_node

    def simulate(self, state):
        """
        Play a random game to the end and score the finished board
        :param state: State from the search method
        :return: Score: +1 if Max wins, -1 if Min wins, 0 if draw
        """
        current_state = state.copy()
        while not current_state.is_game_over():
            current_state = current_state.perform(random.choice(current_state.valid_actions()))

        score = current_state.current_score()
        return 1 if score > 0 else -1 if score < 0 else 0


class SubmissionImproved(Submission):
    def __call__(self, state):
        return ImprovedMCTS(self.board_size, self.win_size).search(state, 250)
