import math


class BiomeDistributor:

    def __init__(self):
        self.biomes = (
            # Format: ("Name", Temperature_Celsius, Moisture_Percent, 1, (R, G, B))

            # --- HOT ZONE (Equator Belts) ---
            ("Hot Desert",          38,   8,  1, (255, 128, 0)),   # Hot, bone-dry
            ("Savanna",             28,  35,  1, (255, 182, 71)),  # Warm, semi-dry seasonal grass
            ("Tropical Rainforest", 26,  92,  1, (102, 204, 0)),  # Warm, max saturation canopy

            # --- TEMPERATE ZONE (Mid-Latitudes) ---
            ("Grassland",           18,  38,  1, (0, 153, 0)),     # Mild plains, low-mid rain
            ("Temperate Forest",    12,  68,  1, (76, 153, 0)),    # Mild, classic woodland rain
            ("Swamp",               20,  96,  1, (51, 102, 0)),    # FIXED: High temperature + high water table

            # --- SUB-ARCTIC ZONE (High-Latitudes / High Hills) ---
            ("Cold Desert",         -5,  12,  1, (153, 255, 255)), # Freezing, dry plateau sand
            ("Taiga",               -2,  48,  1, (153, 255, 153)), # ADJUSTED: Catches mid-moisture sub-zero slopes
            ("Boreal Forest",        3,  76,  1, (0, 102, 0)),     # Chilly, wet coniferous woodlands

            # --- ALPINE & POLAR ZONE (Peak Summits / Outer Edges) ---
            ("Alpine Tundra",      -14,  32,  1, (140, 175, 120)), # Freezing frost moss, low-mid moisture moisture
            ("Mountain Scree",     -16,  14,  1, (0, 153, 153)),   # Freezing barren shale, dry air
            ("Glacial Icecap",     -32,  42,  1, (0, 204, 204))    # Complete frozen permafrost
        )
        self.extreme_biome = (
            ("Deep Ocean", 0, 100, 0, (0, 0, 153)),
            ("Ocean", 15, 100, 0, (0, 0, 204)),
            ("Icy Shore", -10, 90, 1, (115, 210, 250)),
            ("Beach", 20, 90, 1, (238, 234, 121)),
            ("Mountains", 10, 50, 1, (160, 160, 160)),
            ("Icy Peaks", -10, 10, 1, (204, 229, 255)),
            ("River", 10, 98, 1, (51, 51, 255))
        )

        self.icy_shore_threshold = 0.35
        self.ocean_level = 0.05
        self.sea_level = 0.15
        self.beach_threshold = 0.2
        self.mountain_threshold = 0.45
        self.icy_peak_threshold = 0.7

        self.temperature_weight = 1
        self.moisture_weight = 0.4

    @staticmethod
    def remap(noise_value, old_min, old_max, new_min, new_max):
        return new_min + ((noise_value - old_min) * (new_max - new_min)) / (old_max - old_min)

    @staticmethod
    def normalize(value):
        return (value + 1.0) / 2.0

    @staticmethod
    def denormalize(value):
        return value * 2.0 + 1.0

    @staticmethod
    def cap_value(minimum, maximum, value):
        return float(max(minimum, min(maximum, value)))

    @staticmethod
    def calculate_latitude(step, y):
        return math.cos(math.pi + step * y)

    def calculate_temperature(self, temperature_noise, altitude, latitude):
        raw_temp = self.normalize(temperature_noise)
        temperature = (latitude * 0.7) + (raw_temp * 0.3)
        temperature -= altitude * 0.3

        return self.denormalize(temperature)

    def calculate_moisture(self, moisture_noise, altitude, temperature):
        land_range = self.mountain_threshold - self.beach_threshold
        coastal_influence = 1.0 - ((altitude - self.beach_threshold) / land_range)

        moisture = self.normalize(moisture_noise)

        moisture = (coastal_influence * 0.7) + (moisture * 0.3)
        moisture = self.cap_value(-1, 1, moisture)

        # temp_factor = (temperature + 1) / 2
        # moisture_capacity = min(0.35, temp_factor ** 1.5)
        #
        # moisture = (moisture + 1.0) / 2.0 * moisture_capacity
        #
        # moisture = (moisture - 0.5) * 1.4 + 0.5
        #
        # moisture = max(0.0, min(1.0, moisture))

        return self.denormalize(moisture)

    def get_river_intensity(self):
        pass

    def define_biome(self, temperature, moisture):
        closest = self.biomes[0]
        min_dist = float('inf')

        for biome in self.biomes:
            dt = (temperature - biome[1])**2
            dm = (moisture - biome[2])**2

            dist = (dt * self.temperature_weight) + (dm * self.moisture_weight)

            if dist < min_dist:
                min_dist = dist
                closest = biome

        return Biome(closest)


class Biome:

    def __init__(self, data = None):
        self.name = None
        self.temperature = None
        self.moisture = None
        self.passability = None
        self.bg_color = None

        if data:
            self.get_data(data)

    def get_data(self, data):
        self.name = data[0]
        if not self.temperature:
            self.temperature = data[1]
        if not self.moisture:
            self.moisture = data[2]
        self.passability = data[3]
        self.bg_color = data[4]


class EmptyBiome:
    """
        Placeholder for map rendering when map is still loading
    """
    def __init__(self):
        self.name = "Empty"
        self.bg_color = (0, 0, 0)