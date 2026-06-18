class UniquenessChecker:

    def __init__(self):
        self.generated_names = set()

    def is_unique(self, name):

        if name in self.generated_names:
            return False

        self.generated_names.add(name)
        return True

    def total_names(self):
        return len(self.generated_names)