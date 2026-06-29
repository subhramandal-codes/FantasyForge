from src.generators.base_generator import BaseGenerator


class HumanGenerator(BaseGenerator):

    def __init__(self):

        super().__init__(
            "Human",
            "data/syllables/human.json",
            "data/generated/human_names.json"
        )