import random

import numpy as np
import math

from noise_generator.cpp_functions import noise, apply_distance_function

from world.map_tile import MapTile

from world.biomes.biome import Range, BIOMES


class NoiseFunction:

    VALUE = 0
    SIMPLEX2 = 1
    SIMPLEX2S = 2
    PERLIN = 3


class MapGenerator:
    START_LOCATION_RANDOM_COEF = 95

    OCEAN = Range(-1, 0.1)
    BEACH = Range(0.1, 0.15)
    PLAINS = Range(0.1, 1)

    def __init__(self, width, height, chunk_width, chunk_height,
                 seed=0, tile_size: float = 16.0, magnification: int = 1):
        self.width = width
        self.height = height
        self.chunk_width = chunk_width
        self.chunk_height = chunk_height
        self.seed = seed
        self.tile_size = tile_size * magnification
        self.magnification = magnification

    def define_biome(self, noise_value):
        if self.OCEAN.in_range(noise_value):
            return BIOMES["ocean"]
        elif self.PLAINS.in_range(noise_value):
            return BIOMES["land"]
        return None

    def spiral_grid(self, max_steps, start_x = 0, start_y = 0, step_size = 1):
        x, y = start_x, start_y
        dx, dy = 1, 0
        step_length = 1
        steps_taken = 0
        turns = 0

        for _ in range(max_steps):
            if 0 <= x < self.width * self.magnification and 0 <= y < self.height * self.magnification:
                yield x, y
            x += dx * step_size
            y += dy * step_size
            steps_taken += 1

            if steps_taken == step_length:
                steps_taken = 0
                dx, dy = -dy, dx
                turns += 1
                if turns % 2 == 0:
                    step_length += 1

    def get_noise(self, x, y):
        noise_value = noise(x / self.tile_size,
                            y / self.tile_size,
                            self.seed, noise_type=NoiseFunction.PERLIN)
        noise_value = apply_distance_function(
            noise_value,
            float(x), float(y), self.width, self.height,
            _magnification=self.magnification
        )
        return noise_value

    def get_starting_location(self, is_random: bool = False):
        world_center = self.width * self.magnification // 2, self.height * self.magnification // 2
        land_tile = None

        for x, y in self.spiral_grid(self.width * self.height, world_center[0], world_center[1], self.magnification):
            height = self.get_noise(x, y)
            if not land_tile:
                land_tile = x, y
            if self.define_biome(height) == BIOMES["land"]:
                if is_random and random.randint(1, 101) > self.START_LOCATION_RANDOM_COEF:
                    return x, y
                elif not is_random:
                    return x, y
        return land_tile

    def generate_initial_map(self, start_x, start_y, width, height):
        """
        Generates map at start of the game.
        :param start_x:
        :param start_y:
        :param width: in chunks
        :param height: in chunks
        :return: ndarray(width * chunk width, height * chunk height)
        """
        world_map: np.ndarray = np.array([])

        for y in range(start_y // self.chunk_height - height // 2, start_y // self.chunk_height + math.ceil(height / 2)):

            temp_map: np.ndarray = np.array([])
            for x in range(start_x // self.chunk_width - width // 2, start_x // self.chunk_width + math.ceil(width / 2)):
                chunk = self.generate_by_chunk(x, y)
                if temp_map.size == 0:
                    temp_map = chunk
                    continue
                temp_map = np.concatenate((temp_map, chunk), axis=0)

            if world_map.size == 0:
                world_map = temp_map
                continue
            world_map = np.concatenate((world_map, temp_map), axis=1)

        return world_map.reshape((width * self.chunk_width, height * self.chunk_height))

    def generate_by_chunk(self, chunk_x, chunk_y):
        chunk: np.ndarray = np.zeros(
            (self.chunk_width, self.chunk_height), dtype=MapTile
        )
        for y in range(chunk_y * self.chunk_height, (chunk_y + 1) * self.chunk_height):
            for x in range(chunk_x * self.chunk_width, (chunk_x + 1) * self.chunk_width):
                noise_value = self.get_noise(x, y)
                biome = self.define_biome(noise_value)
                chunk[x % self.chunk_width][y % self.chunk_height] = MapTile(biome)

        return chunk
