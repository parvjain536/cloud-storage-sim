def print_line():
    print("=" * 50)


def validate_int(value, name="value"):
    try:
        return int(value)
    except ValueError:
        print(f"Invalid {name}. Please enter a number.")
        return None


def pretty_print_blocks(blocks):
    print("\nDisk Visualization:")
    for i, block in enumerate(blocks):
        if block is None:
            print(f"[{i}: Free]", end=" ")
        else:
            print(f"[{i}: {block}]", end=" ")
    print("\n")


def menu():
    print("\n")
    print_line()
    print(" CLOUD STORAGE ANALYZER DASHBOARD ")
    print_line()
    print("1. Create File")
    print("2. Show Disk")
    print("3. Show Stats")
    print("4. Delete File")
    print("5. Exit")
    print_line()