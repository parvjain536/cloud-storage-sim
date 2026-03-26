class Disk:
    def __init__(self, total_blocks):
        self.total_blocks = total_blocks
        self.blocks = [None] * total_blocks  # None = free block

    def show_disk(self):
        print("\nDisk Status:")
        for i, block in enumerate(self.blocks):
            status = "Free" if block is None else f"Used({block})"
            print(f"Block {i}: {status}")