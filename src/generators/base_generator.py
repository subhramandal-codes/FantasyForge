import json
import os

from src.algorithms.combinator import combine_parts
from src.models.character_name import CharacterName


class BaseGenerator:

    def __init__(self, race, file_path):
        self.race = race
        self.file_path = file_path

    def load_syllables(self):

        project_root = os.path.dirname(
            os.path.dirname(
                os.path.dirname(os.path.abspath(__file__))
            )
        )

        full_path = os.path.join(project_root, self.file_path)

        with open(full_path, "r") as file:
            data = json.load(file)

        return data

    def generate_name(self):

        data = self.load_syllables()

        name = combine_parts(
            data["prefixes"],
            data["middles"],
            data["suffixes"]
        )

        return CharacterName(name, self.race)
    
    