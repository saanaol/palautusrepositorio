POINT_NAMES = ("Love", "Fifteen", "Thirty", "Forty")
DEUCE_POINTS = 3
MIN_POINTS_TO_WIN = 4
ADVANTAGE_LEAD = 1
WINNING_LEAD = 2


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_points = self.player1_points + 1
        else:
            self.player2_points = self.player2_points + 1

    def get_score(self):
        if self.player1_points == self.player2_points:
            return self._get_tied_score()
        if (self.player1_points >= MIN_POINTS_TO_WIN
            or self.player2_points >= MIN_POINTS_TO_WIN
):
            return self._get_endgame_score()
        return self._get_normal_score()

    def _get_tied_score(self):
        if self.player1_points >= DEUCE_POINTS:
            return "Deuce"
        return f"{POINT_NAMES[self.player1_points]}-All"

    def _get_endgame_score(self):
        point_difference = self.player1_points - self.player2_points
        if point_difference == ADVANTAGE_LEAD:
            return "Advantage player1"
        if point_difference == -ADVANTAGE_LEAD:
            return "Advantage player2"
        if point_difference >= WINNING_LEAD:
            return "Win for player1"
        return "Win for player2"

    def _get_normal_score(self):
        player1_score = POINT_NAMES[self.player1_points]
        player2_score = POINT_NAMES[self.player2_points]
        return f"{player1_score}-{player2_score}"