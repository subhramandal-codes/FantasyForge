from src.algorithms.uniqueness_checker import UniquenessChecker
from src.services.statistics_service import StatisticsService
from src.utils.exceptions import NameSpaceExhausted


class NameService:

    def __init__(self, generator):
        self.generator = generator
        self.uniqueness_checker = UniquenessChecker()

        self.stats_service = StatisticsService(
            "data/syllables/elf.json",
            "data/generated/names.json"
        )

    def generate_unique_name(self):

        if not self.stats_service.has_remaining_names():
            raise NameSpaceExhausted(
                "No unique names remain."
            )

        while True:

            character = self.generator.generate_name()

            if self.uniqueness_checker.is_unique(character.name):
                return character