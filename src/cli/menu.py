from src.generators.elf_generator import ElfGenerator
from src.services.name_service import NameService
from src.services.statistics_service import StatisticsService
from src.utils.exceptions import NameSpaceExhausted


def run_menu():

    generator = ElfGenerator()

    service = NameService(generator)

    stats_service = StatisticsService(
        "data/syllables/elf.json",
        "data/generated/names.json"
    )

    while True:

        print("\n" + "=" * 35)
        print("FantasyForge Name Generator")
        print("=" * 35)

        print("1. Generate Names")
        print("2. View Statistics")
        print("3. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":

            count = int(
                input("How many names to generate? ")
            )

            print("\nGenerated Names")
            print("-" * 20)

            try:

                for _ in range(count):

                    character = (
                        service.generate_unique_name()
                    )

                    print(character)

            except NameSpaceExhausted as e:
                print(e)

        elif choice == "2":

            stats = (
                stats_service.calculate_stats()
            )

            print("\nStatistics")
            print("-" * 20)

            for key, value in stats.items():
                print(f"{key}: {value}")

        elif choice == "3":

            print("Goodbye!")
            break

        else:

            print("Invalid option.")