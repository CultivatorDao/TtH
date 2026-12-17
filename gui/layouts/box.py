import tcod
from numpy import strings

from gui.layouts.layout import Layout


class Box(Layout):

    def __init__(self, width, height, children=None, x=0, y=0):
        if children is None:
            children = []
        super().__init__(children,x, y)
        self._width = width
        self._height = height

    @property
    def width(self) -> int:
        if self._width:
            return self._width
        return 1

    @property
    def height(self) -> int:
        if self._height:
            return self._height
        else:
            return 1

    @height.setter
    def height(self, height):
        self._height = height
    @width.setter
    def width(self, width):
        self._width = width

    def draw(self, console: tcod.console.Console) -> None:
        self.align_content()
        console.draw_frame(x=self.x, y=self.y, width=self.width, height=self.height)
