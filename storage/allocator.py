class Allocator:
    def __init__(self, disk):
        self.disk = disk

    # CONTIGUOUS ALLOCATION

    def allocate_contiguous(self, file):
        count = 0
        start = -1

        for i in range(len(self.disk.blocks)):
            if self.disk.blocks[i] is None:
                if count == 0:
                    start = i
                count += 1

                if count == file.size:
                    for j in range(start, start + file.size):
                        self.disk.blocks[j] = file.name
                        file.blocks_allocated.append(j)
                    return True
            else:
                count = 0

        return False

    # DEALLOCATION (DELETE FILE)
    
    def deallocate(self, file):
        for block in file.blocks_allocated:
            self.disk.blocks[block] = None

        file.blocks_allocated.clear()