from src.generators.base_generator import BaseGenerator


class ElfGenerator(BaseGenerator):

    def __init__(self):
        super().__init__(
            "Elf",
            "data/syllables/elf.json",
            "data/generated/elf_names.json"
        )