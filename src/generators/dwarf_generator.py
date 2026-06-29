from src.generators.base_generator import BaseGenerator


class DwarfGenerator(BaseGenerator):

    def __init__(self):

        super().__init__(
            "Dwarf",
            "data/syllables/dwarf.json",
            "data/generated/dwarf_names.json"
        )