from src.generators.base_generator import BaseGenerator


class OrcGenerator(BaseGenerator):

    def __init__(self):

        super().__init__(
            "Orc",
            "data/syllables/orc.json",
            "data/generated/orc_names.json"
        )