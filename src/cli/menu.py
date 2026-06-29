from src.services.name_service import NameService
from src.utils.exceptions import NameSpaceExhausted
from src.generators.generator_factory import GeneratorFactory


def get_race_choice():

    while True:

        print("\nSelect Race")
        print("1. Elf")
        print("2. Dwarf")
        print("3. Orc")
        print("4. Human")

        choice = input("Choose race: ").strip()

        if choice in ("1", "2", "3", "4"):
            return choice

        print("Invalid choice. Please enter a number between 1 and 4.\n")


def get_menu_choice():

    while True:

        print("\n" + "=" * 35)
        print("FantasyForge Name Generator")
        print("=" * 35)

        print("1. Generate Names")
        print("2. View Statistics")
        print("3. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice in ("1", "2", "3"):
            return choice

        print("Invalid menu option. Please enter 1, 2 or 3.\n")


def get_positive_integer(prompt):

    while True:

        user_input = input(prompt).strip()

        try:

            value = int(user_input)

            if value <= 0:
                print("Please enter a positive whole number.\n")
                continue

            return value

        except ValueError:

            print("Invalid input. Please enter a positive whole number.\n")


def run_menu():

    race_choice = get_race_choice()

    generator = GeneratorFactory.create_generator(race_choice)

    service = NameService(generator)

    while True:

        choice = get_menu_choice()

        if choice == "1":

            count = get_positive_integer(
                "How many names to generate? "
            )

            print("\nGenerated Names")
            print("-" * 20)

            try:

                for _ in range(count):

                    character = service.generate_unique_name()

                    print(character)

            except NameSpaceExhausted as e:

                print(e)

        elif choice == "2":

            stats = service.get_statistics()

            print("\nStatistics")
            print("-" * 20)

            for key, value in stats.items():
                print(f"{key}: {value}")

        elif choice == "3":

            print("Goodbye!")
            break