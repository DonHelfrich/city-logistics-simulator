class Freight:

    def __init__(self, name, load_time, unload_time):
        self.name = name
        self.load_time = load_time
        self.unload_time = unload_time


FREIGHT_TYPES = [
    Freight("standard", 2, 2),
    Freight("heavy", 5, 5),
    Freight("fragile", 3, 4)
]