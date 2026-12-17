import tcod
from collections import defaultdict
from itertools import groupby

from gui.layouts.box import Box


class GridLayout(Box):

    def __init__(self, width, height, pattern: list[list[int]], x=0, y=0, children=None):
        super().__init__(width, height, children, x, y)
        self.pattern = pattern

    @property
    def rows(self):
        return len(self.pattern)

    @property
    def columns(self):
        return len(self.pattern[0])

    @property
    def tile_width(self):
        return self.width // self.columns

    @property
    def tile_height(self):
        return self.height // self.rows

    @property
    def arrangement(self):
        # 1. Remove consecutive duplicate rows
        unique_rows = [row for row, _ in groupby(self.pattern)]
        # 2. Transpose, remove consecutive duplicate columns, and transpose back
        unique_cols = [col for col, _ in groupby(zip(*unique_rows))]
        return [list(row) for row in zip(*unique_cols)]

    def process_pattern(self):
        rows = defaultdict(set)
        cols = defaultdict(set)

        for r, row in enumerate(self.pattern):
            for c, val in enumerate(row):
                rows[val].add(r)
                cols[val].add(c)

        return {
            val: (min(rows[val]), min(cols[val]), len(rows[val]), len(cols[val]))
            for val in rows
        }

    def align_content(self):
        pattern = self.process_pattern()

        for index, (start_row, start_col, row_span, col_span) in pattern.items():
            child = self.children[index]
            child.width = (self.tile_width * col_span)
            child.height = (self.tile_height * row_span)
            child.x = self.x + (start_col * self.tile_width)
            child.y = self.y + (start_row * self.tile_height)

    def draw(self, console: tcod.console.Console) -> None:
        self.align_content()
        for obj in self.children:
            obj.draw(console)