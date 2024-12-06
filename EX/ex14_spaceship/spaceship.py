"""Among us."""


class Crewmate:
    """Crewmate class."""

    def __init__(self, color, role, tasks: int = 10):
        """Initialize."""
        self.color = color.capitalize()
        roles = ["Crewmate", "Sheriff", "Guardian Angel", "Altruist"]
        role = role.title()
        if role not in roles:
            self.role = "Crewmate"
        else:
            self.role = role
        self.tasks = tasks
        self.protected = False

    def __repr__(self):
        """Create a string representation."""
        return f"{self.color}, role: {self.role}, tasks left: {self.tasks}."

    def complete_task(self):
        """Complete task."""
        if self.tasks > 0:
            self.tasks -= 1


class Impostor:
    """Impostor class."""

    def __init__(self, color: str):
        """Initialize impostor class."""
        self.color = color.capitalize()
        self.kills = 0

    def __str__(self):
        """Create string representation."""
        return f"Impostor {self.color}, kills: {self.kills}."


class Spaceship:
    """Spaceship class."""

    def __init__(self):
        """Initialize spaceship class."""
        self.crewmates = []
        self.impostors = []
        self.dead_players = []

    def get_crewmate_list(self):
        """Return crewmates."""
        return self.crewmates

    def get_impostor_list(self):
        """Return impostors."""
        return self.impostors

    def get_dead_players(self):
        """Return dead players."""
        return self.dead_players

    def add_crewmate(self, crewmate: Crewmate):
        """Add crewmate."""
        if isinstance(crewmate, Impostor):
            return f"{crewmate.color} is an impostor."
        if crewmate.color in [player.color for player in self.crewmates + self.impostors + self.dead_players]:
            return f"{crewmate.color} already exists in the game."
        self.crewmates.append(crewmate)
        return f"{crewmate.color} added as a crewmate."

    def add_impostor(self, impostor: Impostor):
        """Add impostor."""
        if isinstance(impostor, Crewmate):
            return f"{impostor.color} is a crewmate."
        if impostor.color in [player.color for player in self.crewmates + self.impostors + self.dead_players]:
            return f"{impostor.color} already exists in the game."
        if len(self.impostors) >= 3:
            return "No more than three impostors allowed."
        self.impostors.append(impostor)
        return f"{impostor.color} added as an impostor."

    def kill_impostor(self, sheriff: Crewmate, color: str):
        """Kill impostor."""
        if sheriff.role != "Sheriff":
            return f"{sheriff.color} is not a sheriff."
        if sheriff in self.dead_players:
            return f"{sheriff.color} is dead."
        if sheriff not in self.crewmates:
            return f"{sheriff.color} is not a crewmate."
        if sheriff.role == "Sheriff":
            impostor = next((impostor for impostor in self.impostors if impostor.color == color.capitalize()), None)
            if impostor:
                self.impostors.remove(impostor)
                self.dead_players.append(impostor)
                return f"{impostor.color} is dead."
            else:
                self.crewmates.remove(sheriff)
                self.dead_players.append(sheriff)
                return f"{sheriff.color} has died."

    def revive_crewmate(self, altruist: Crewmate, dead_crewmate: Crewmate):
        """Revive crewmate."""
        if altruist.role != "Altruist":
            return f"{altruist.color} is not an Altruist and cannot revive others."
        if altruist not in self.crewmates:
            return f"{altruist.color} is not in the crewmates list and cannot revive others."
        if dead_crewmate not in self.dead_players:
            return f"{dead_crewmate} is not in the dead players list and cannot be revived."
        if altruist.role == "Altruist":
            if dead_crewmate.role == "Crewmate":
                self.crewmates.remove(altruist)
                self.dead_players.append(altruist)
                self.dead_players.remove(dead_crewmate)
                self.crewmates.append(dead_crewmate)

    def protect_crewmate(self, guardian_angel: Crewmate, crewmate_to_protect: Crewmate):
        """Protect crewmate."""
        for crewmate in self.crewmates:
            if not crewmate.protected:
                if guardian_angel.role == "Guardian Angel":
                    if not any(crewmate.protected for crewmate in self.crewmates):
                        if guardian_angel in self.dead_players:
                            if crewmate_to_protect in self.crewmates:
                                crewmate_to_protect.protected = True

    def kill_crewmate(self, impostor: Impostor, color: str):
        """Kill crewmate."""
        if impostor in self.impostors:
            victim = next((crewmate for crewmate in self.crewmates if crewmate.color == color.capitalize()), None)
            if not victim:
                return f"{impostor.color} is not alive."
            if victim.protected:
                victim.protected = False
                return f"{color} was protected."
            else:
                self.crewmates.remove(victim)
                self.dead_players.append(victim)
                impostor.kills += 1

    def sort_crewmates_by_tasks(self):
        """Sort crewmates by tasks."""
        return sorted(self.crewmates, key=lambda crewmate: crewmate.tasks)

    def sort_impostors_by_kills(self):
        """Sort impostors by kills."""
        return sorted(self.impostors, key=lambda impostor: impostor.kills, reverse=True)

    def get_regular_crewmates(self):
        """Return regular crewmates."""
        result = []
        for crewmate in self.crewmates:
            if crewmate.role == "Crewmate":
                result.append(crewmate)
        return result

    def get_role_of_player(self, color: str):
        """Get role of player."""
        for player in self.crewmates:
            if player.color == color.capitalize():
                return player.role
        for player in self.impostors:
            if player.color == color.capitalize():
                return "Impostor"

    def get_crewmate_with_most_tasks_done(self):
        """Get crewmates with most tasks done."""
        sorted_tasks = self.sort_crewmates_by_tasks()
        return sorted_tasks[0]

    def get_impostor_with_most_kills(self):
        """Get impostors with most kills."""
        sorted_kills = self.sort_impostors_by_kills()
        return sorted_kills[0]


if __name__ == "__main__":
    print("Spaceship.")

    spaceship = Spaceship()
    print(spaceship.get_dead_players())  # -> []
    print()

    print("Let's add some crewmates.")
    red = Crewmate("Red", "Crewmate")
    white = Crewmate("White", "Impostor")
    yellow = Crewmate("Yellow", "Guardian Angel", tasks=5)
    green = Crewmate("green", "Altruist")
    blue = Crewmate("BLUE", "Sheriff", tasks=0)

    print(red)  # -> Red, role: Crewmate, tasks left: 10.
    print(white)  # -> White, role: Crewmate, tasks left: 10.
    print(yellow)  # -> Yellow, role: Guardian Angel, tasks left: 5.
    print(blue)  # -> Blue, role: Sheriff, tasks left: 0.
    print()

    print("Let's make Yellow complete a task.")
    yellow.complete_task()
    print(yellow)  # ->  Yellow, role: Guardian Angel, tasks left: 4.
    print()

    print("Adding crewmates to Spaceship:")
    spaceship.add_crewmate(red)
    spaceship.add_crewmate(white)
    spaceship.add_crewmate(yellow)
    spaceship.add_crewmate(green)
    print(spaceship.get_crewmate_list())  # -> [Red, role: Crewmate, tasks left: 10., White, role: Crewmate, tasks left: 10., Yellow, role: Guardian Angel, tasks left: 4., Green, role: Altruist, tasks left: 10.]

    spaceship.add_impostor(blue)  # Blue cannot be an Impostor.
    print(spaceship.get_impostor_list())  # -> []
    spaceship.add_crewmate(blue)
    print()

    print("Now let's add impostors.")
    orange = Impostor("orANge")
    black = Impostor("black")
    purple = Impostor("Purple")
    spaceship.add_impostor(orange)
    spaceship.add_impostor(black)

    spaceship.add_impostor(Impostor("Blue"))  # Blue player already exists in Spaceship.
    spaceship.add_impostor(purple)
    spaceship.add_impostor(Impostor("Pink"))  # No more than three impostors can be on Spaceship.
    print(spaceship.get_impostor_list())  # -> [Impostor Orange, kills: 0., Impostor Black, kills: 0., Impostor Purple, kills: 0.]
    print()

    print("The game has begun! Orange goes for the kill.")
    spaceship.kill_crewmate(orange, "yellow")
    print(orange)  # -> Impostor Orange, kills: 1.
    spaceship.kill_crewmate(black, "purple")  # You can't kill another Impostor, silly!
    print(spaceship.get_dead_players())  # -> [Yellow, role: Guardian Angel, tasks left: 4.]
    print()

    print("Yellow is a Guardian angel, and can protect their allies when dead.")
    spaceship.protect_crewmate(yellow, green)
    print(green.protected)  # -> True
    spaceship.kill_crewmate(orange, "green")
    print(green in spaceship.dead_players)  # -> False
    print(green.protected)  # -> False
    print()

    print("Green revives their ally.")
    spaceship.kill_crewmate(purple, "RED")
    spaceship.revive_crewmate(green, red)
    print(red in spaceship.dead_players)  # -> False
    print()

    print("Let's check if the sorting and filtering works correctly.")

    red.complete_task()
    print(spaceship.get_role_of_player("Blue"))  # -> Sheriff
    spaceship.kill_crewmate(purple, "blue")
    print(spaceship.sort_crewmates_by_tasks())  # -> [Red, role: Crewmate, tasks left: 9., White, role: Crewmate, tasks left: 10.]
    print(spaceship.sort_impostors_by_kills())  # -> [Impostor Purple, kills: 2., Impostor Orange, kills: 1., Impostor Black, kills: 0.]
    print(spaceship.get_regular_crewmates())  # -> [White, role: Crewmate, tasks left: 10., Red, role: Crewmate, tasks left: 9.]

    print("Spaceship.")

    spaceship = Spaceship()
    crewmate1 = Crewmate("yElLow", "crewmate")
    crewmate2 = Crewmate("Yellow", "Guardian Angel")

    print(crewmate1 == crewmate2)  # False
