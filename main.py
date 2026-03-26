from storage.disk import Disk
from storage.file import File
from storage.allocator import Allocator
from analyzer.stats import Analyzer
from utils.helpers import menu, validate_int, pretty_print_blocks

disk = Disk(20)
allocator = Allocator(disk)
analyzer = Analyzer(disk)

files = {}

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("File name: ")
        size = validate_int(input("Size (blocks): "), "size")

        if size is None:
            continue

        file = File(name, size)
        success = allocator.allocate_contiguous(file)

        if success:
            files[name] = file
            print("File allocated successfully")
        else:
            print("Not enough contiguous space")

    elif choice == "2":
        pretty_print_blocks(disk.blocks)

    elif choice == "3":
        used, free = analyzer.disk_usage()
        frag = analyzer.fragmentation()

        print(f"Used: {used}, Free: {free}")
        print(f"Fragments: {frag}")

    elif choice == "4":
        name = input("Enter file name to delete: ")

        if name in files:
            allocator.deallocate(files[name])
            del files[name]
            print("File deleted successfully")
        else:
            print("File not found")

    elif choice == "5":
        break