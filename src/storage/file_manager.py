import json
import os

from src.repository.repository import Repository


class FileManager(Repository):

    def __init__(self, file_path):
        self.file_path = file_path

    def load_names(self):

        if not os.path.exists(self.file_path):
            return []

        try:

            with open(self.file_path, "r") as file:
                return json.load(file)

        except json.JSONDecodeError:
            return []

    def save_names(self, names):

        with open(self.file_path, "w") as file:
            json.dump(
                names,
                file,
                indent=4
            )