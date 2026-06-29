from src.storage.file_manager import FileManager


class UniquenessChecker:

    def __init__(self,storage_file):

        self.file_manager = FileManager(
            storage_file
        )

        stored_names = self.file_manager.load_names()

        self.generated_names = set(stored_names)

    def is_unique(self, name):

        if name in self.generated_names:
            return False

        self.generated_names.add(name)

        self.file_manager.save_names(
            list(self.generated_names)
        )

        return True

    def total_names(self):
        return len(self.generated_names)