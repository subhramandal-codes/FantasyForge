from src.generators.elf_generator import ElfGenerator
from src.services.name_service import NameService
from src.services.statistics_service import StatisticsService
from src.utils.exceptions import NameSpaceExhausted

def main():

    generator = ElfGenerator()

    service = NameService(generator)

    for _ in range(10):
        try:
            character = service.generate_unique_name()
            print(character)
        except NameSpaceExhausted as e:
            print(e)

    stats=StatisticsService(
        "data/syllables/elf.json",
        "data/generated/names.json"
    )

    results= stats.calculate_stats()
    print("\n=== Statistics ===")

    for key,value in results.items():
        print(f"{key}:{value}")



if __name__ == "__main__":
    main()