class UniquenessChecker:

    def __init__(self, repository):

        self.repository = repository

        stored_names = self.repository.load_names()

        self.generated_names = set(stored_names)

    def is_unique(self, name):

        if name in self.generated_names:
            return False

        self.generated_names.add(name)

        self.repository.save_names(
            sorted(self.generated_names)
        )

        return True

    def total_names(self):
        return len(self.generated_names)