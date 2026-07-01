from src.algorithms.uniqueness_checker import UniquenessChecker
from src.services.statistics_service import StatisticsService
from src.utils.exceptions import NameSpaceExhausted
from src.storage.file_manager import FileManager


class NameService:

    def __init__(self, generator):

        self.generator = generator

        repository = FileManager(
            generator.storage_file
        )

        self.uniqueness_checker = UniquenessChecker(
            repository      
        )

        self.stats_service = StatisticsService(
            generator.file_path,
            repository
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

    def get_statistics(self):
        return self.stats_service.calculate_stats()