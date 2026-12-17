import tcod
from numpy.f2py.auxfuncs import throw_error

from gui.layouts.box import Box


class BoxContainer(Box):

    def __init__(self, width, height, title=None, children=None, x=0, y=0):
        super().__init__(width, height, children, x=0, y=0)
        self.title = title

    def align_content(self):
        if self.children:
            self.children[0].x = self.x + 1
            self.children[0].y = self.y + 1

    def draw(self, console: tcod.console.Console) -> None:
        self.align_content()
        console.draw_frame(x=self.x, y=self.y, width=self.width, height=self.height)
        if self.title:
            console.print(x=self.x + self.width // 2 - len(self.title) // 2, y=self.y, string=self.title)
        if self.children:
            self.children[0].draw(console)