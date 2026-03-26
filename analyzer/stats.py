class Analyzer:
    def __init__(self, disk):
        self.disk = disk

    def disk_usage(self):
        used = sum(1 for b in self.disk.blocks if b is not None)
        free = self.disk.total_blocks - used
        return used, free

    def fragmentation(self):
        fragments = 0
        in_free = False

        for block in self.disk.blocks:
            if block is None:
                if not in_free:
                    fragments += 1
                    in_free = True
            else:
                in_free = False

        return fragments