class CharacterName:
    def __init__(self, name, race):
        self.name = name
        self.race = race

    def __str__(self):
        return f"{self.name} ({self.race})"