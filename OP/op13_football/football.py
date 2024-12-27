"""Football OP."""


class Team:
    """Football Team class."""

    def __init__(self, name: str, attack: int, defence: int):
        """
        Initialize Team object. Team should have score count, which is initially 0.

        :param name: team's name.
        :param attack: team's attack value.
        :param defence: team's defence value.
        """""
        self.name = name
        self.score = 0
        self.attack = attack
        self.defence = defence

    def train(self) -> None:
        """
        Train the team.

        +1 to defence
        +1 to attack
        :return: None.
        """
        self.attack += 1
        self.defence += 1
        return None

    def get_score(self) -> int:
        """
        Return team's score.

        :return: score.
        """
        return self.score

    def set_score(self, score: int):
        """
        Set score.

        :param score: score value.

        :return: None.
        """
        self.score = score

    def get_attack(self) -> int:
        """
        Return attack value.

        :return: attack value.
        """
        return self.attack

    def get_defence(self) -> int:
        """
        Return defence value.

        :return: defence value.
        """
        return self.defence

    def get_name(self) -> str:
        """
        Get team's name.

        :return: team's name.
        """
        return self.name

    def __repr__(self):
        """Format the string of the team as: '[name]'."""
        return self.name


class League:
    """Football League class."""

    def __init__(self, name: str, teams: list):
        """
        Initialize League object.

        :param name: league name.
        :param teams: list of teams in league.
        """
        self.name = name
        self.teams = teams
        self.scoreboard = {team: 0 for team in teams}

    def add_team(self, team: Team) -> None:
        """
        Add team to league.

        A league can contain a maximum of 10 teams.
        If team gets added then it must also show up on the scoreboard.

        :param team: Team object.
        """
        if team not in self.teams and len(self.teams) < 10:
            self.teams.append(team)
            self.scoreboard[team] = 0

    def remove_team(self, team_name: str) -> None:
        """
        Remove team from league by name.

        Team should also be removed from scoreboard.

        :param team_name: Name of team to remove from league.
        """
        if team_name in self.teams:
            self.teams.remove(team_name)
            del self.scoreboard[team_name]

    def play_games(self) -> None:
        """
        Each team should play against other team once.

        Create Game object and get the winner.
        Winner gets +1 point to league scoreboard.
        :return: None.
        """
        for i in range(len(self.teams)):
            for j in range(i + 1, len(self.teams)):
                game = Game(self.teams[i], self.teams[j])
                winner = game.play()
                if winner:
                    self.scoreboard[winner] += 1

    def get_first_place(self) -> Team:
        """
        Get first place in the league.

        :return: team on the first place in scoreboard.
        """
        return max(self.scoreboard, key=self.scoreboard.get)

    def get_last_place(self) -> Team:
        """
        Get last place in the league.

        :return: team on the last place in scoreboard.
        """
        return min(self.scoreboard, key=self.scoreboard.get)

    def clear_scoreboard(self):
        """
        Clear scoreboard (for the new season).

        :return: None.
        """
        for team in self.scoreboard:
            self.scoreboard[team] = 0

    def get_name(self) -> str:
        """Return league name."""
        return self.name

    def get_teams(self) -> list:
        """Get all teams in league."""
        return self.teams

    def get_scoreboard(self) -> dict:
        """Return league scoreboard."""
        return self.scoreboard

    def __repr__(self):
        """Format the string of the league as: '[name]'."""
        return self.name


class Game:
    """Football Game class."""

    def __init__(self, team1: Team, team2: Team):
        """
        Initialize Game object.

        :param team1: first team in the game.
        :param team2: second team in the game.
        """
        self.team1 = team1
        self.team2 = team2

    def play(self) -> object:
        """
        The "play" function simulates a game between two teams, where each team earns points based on their attack
        and defence scores.
        If the scores are tied, the sum of each team's attack and defence points is considered.
        If this still does not resolve the tie, the team whose name comes first alphabetically wins.

        - The function starts by setting the points for both teams: `team1_points` and `team2_points`,
        both initialized to zero.
        - The first part checks which team has the higher attack score and awards a point to that team. If the attack
        scores are equal, it moves on to compare the defence scores.
        - Next, the teams' defence scores are compared. The team with the higher defence score is awarded a point.
        - If both teams are tied in points (e.g., 0-0 or 1-1), the sum of each team's attack and defence scores
        is calculated.
        - The team with the higher total score wins.
        - If the teams' total scores are still tied, the teams are sorted alphabetically by their names. The team that
        comes first alphabetically wins.
        - Once a winner is determined, the winner's score is updated (+1).
        - The function returns the winning team's object.

        :return: winner team object.
        """
        team1_points = 0
        team2_points = 0
        if self.team1.get_attack() > self.team2.get_attack():
            team1_points += 1
        elif self.team1.get_attack() < self.team2.get_attack():
            team2_points += 1

        if self.team1.get_defence() > self.team2.get_defence():
            team1_points += 1
        elif self.team1.get_defence() < self.team2.get_defence():
            team2_points += 1

        if team1_points > team2_points:
            self.team1.set_score(self.team1.get_score() + 1)
            return self.team1
        elif team2_points > team1_points:
            self.team2.set_score(self.team2.get_score() + 1)
            return self.team2
        else:
            team1_total = self.team1.get_attack() + self.team1.get_defence()
            team2_total = self.team2.get_attack() + self.team2.get_defence()

            if team1_total > team2_total:
                self.team1.set_score(self.team1.get_score() + 1)
                return self.team1
            elif team2_total > team1_total:
                self.team2.set_score(self.team2.get_score() + 1)
                return self.team2
            else:
                if self.team1.get_name() < self.team2.get_name():
                    self.team1.set_score(self.team1.get_score() + 1)
                    return self.team1
                else:
                    self.team2.set_score(self.team2.get_score() + 1)
                    return self.team2

    def __repr__(self):
        """Format the string of the game as: '[team1] vs. [team2]'."""
        return f"{self.team1} vs. {self.team2}"
