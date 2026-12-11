from __future__ import annotations

import tcod


class GuiObject:

    def __init__(self, content: list[GuiObject], x: int = 0, y: int = 0):
        self.content = content
        self.x = x
        self.y = y

        self.align_content()

    @property
    def width(self):
        return sum([obj.width for obj in self.content]) + 2

    @property
    def height(self):
        return sum([obj.height for obj in self.content]) + 2

    def align_content(self):
        pass

    def draw(self, console: tcod.console.Console):
        console.draw_frame(x=self.x, y=self.y, width=self.width, height=self.height)
        for obj in self.content:
            obj.draw(console)
