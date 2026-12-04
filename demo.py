import backend

DEMO_STEPS = [
    ("Print database tables", backend.print_tables),
    ("Create tables", backend.create_tables),
    ("Insert initial data", backend.insert_initial_data),
    ("Show parts used across creations", backend.getAllPartsAcrossCreations),
    ("Count created groups", backend.getUserCreatedGroupCount),
    ("Show 26-inch tire IDs", backend.get26InchTireIDs),
    ("Show groups with two or more members", backend.getPopulatedGroups),
    ("Show users and their groups", backend.getUsersAndGroups),
    ("Update part 34 to threaded", backend.updatePart34ToThreaded),
]


def line(char="=", width=66):
    print(char * width)


def header():
    print("\033[2J\033[H", end="")
    line()
    print("                  BIKES R US")
    print("             DATABASE DEMONSTRATION")
    line()
    print()


def pause():
    input("\nPress Enter to return to the menu...")


def run_step(label, function):
    print(f"\nRunning: {label}\n")
    line("-")
    try:
        function()
    except KeyboardInterrupt:
        print("\nOperation interrupted.")
    except Exception as error:
        print(f"\nOperation failed: {error}")
    line("-")
    pause()


def show_project_info():
    print("\nPROJECT: Bikes R Us")
    print("PURPOSE: A cycling community and bike-building database.")
    print("\nDATABASE AREAS")
    print("  Users and profiles")
    print("  Groups and memberships")
    print("  Community posts")
    print("  Bike parts and specialized part details")
    print("  Saved bike creations and their components")
    pause()


def main():
    while True:
        header()
        for number, (label, _) in enumerate(DEMO_STEPS, start=1):
            print(f"  [{number}] {label}")
        print("  [I] Project / database overview")
        print("  [Q] Quit\n")
        choice = input("  Select an option: ").strip().lower()

        if choice.isdigit() and 1 <= int(choice) <= len(DEMO_STEPS):
            label, function = DEMO_STEPS[int(choice) - 1]
            run_step(label, function)
        elif choice == "i":
            show_project_info()
        elif choice in {"q", "quit", "exit"}:
            print("\nThank you for exploring Bikes R Us!")
            break
        else:
            print("\nInvalid selection. Choose an operation number, I, or Q.")
            pause()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting Bikes R Us demo.")
