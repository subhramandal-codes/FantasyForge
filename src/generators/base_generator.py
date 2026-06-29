import json
import os

from src.algorithms.combinator import combine_parts
from src.models.character_name import CharacterName


class BaseGenerator:

    def __init__(self, race, syllable_file, storage_file):

        self.race = race
        self.file_path = syllable_file
        self.storage_file = storage_file

        # Load syllables only once
        self.syllables = self.load_syllables()

    def load_syllables(self):

        project_root = os.path.dirname(
            os.path.dirname(
                os.path.dirname(
                    os.path.abspath(__file__)
                )
            )
        )

        full_path = os.path.join(
            project_root,
            self.file_path
        )

        with open(full_path, "r") as file:
            return json.load(file)

    def generate_name(self):

        name = combine_parts(
            self.syllables["prefixes"],
            self.syllables["middles"],
            self.syllables["suffixes"]
        )

        return CharacterName(
            name,
            self.race
        )