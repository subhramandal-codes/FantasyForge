from src.generators.elf_generator import ElfGenerator
from src.generators.dwarf_generator import DwarfGenerator
from src.generators.orc_generator import OrcGenerator
from src.generators.human_generator import HumanGenerator


class GeneratorFactory:

    @staticmethod
    def create_generator(choice):

        generators = {
            "1": ElfGenerator,
            "2": DwarfGenerator,
            "3": OrcGenerator,
            "4": HumanGenerator
        }

        generator_class = generators.get(choice)

        if generator_class:
            return generator_class()

        return None