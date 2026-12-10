class Biome:

    __slots__ = ("id", "name", "altitude", "temperature", "passability", "bg_color")

    def __init__(self, biome_id, name, altitude, temperature, passability, bg_color):
        self.id = biome_id
        self.name = name
        self.altitude = altitude
        self.temperature = temperature
        self.passability = passability
        self.bg_color = bg_color


BIOMES = {
    "empty": Biome(0, "Empty", altitude=0, temperature=0, passability=1, bg_color=(0, 0, 0)),
    "ocean": Biome(0, "Ocean", altitude=0, temperature=0, passability=1, bg_color=(0, 0, 255)),
    "land": Biome(0, "Land", altitude=0, temperature=0, passability=1, bg_color=(0, 255, 0)),
}


class Range:

    def __init__(self, min_value, max_value):
        self.min = min_value
        self.max = max_value

    def __call__(self, number):
        return self.in_range(number)

    def in_range(self, number):
        return self.min <= number < self.max
