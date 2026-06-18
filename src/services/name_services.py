from src.algorithms.uniqueness_checker import UniquenessChecker


class NameService:

    def __init__(self, generator):
        self.generator = generator
        self.uniqueness_checker = UniquenessChecker()

    def generate_unique_name(self):

        while True:

            character = self.generator.generate_name()

            if self.uniqueness_checker.is_unique(character.name):
                return character