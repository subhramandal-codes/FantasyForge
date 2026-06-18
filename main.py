from src.generators.elf_generator import ElfGenerator
from src.services.name_service import NameService


def main():

    generator = ElfGenerator()

    service = NameService(generator)

    for _ in range(10):

        character = service.generate_unique_name()

        print(character)


if __name__ == "__main__":
    main()