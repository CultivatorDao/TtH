import tcod

from gui.general.gui_object import GuiObject
from gui.general.group import Group


class Layout(GuiObject, Group):

    def __init__(self, children: list[GuiObject], x=0, y=0):
        GuiObject.__init__(self, x, y)
        Group.__init__(self, children)

    @property
    def width(self) -> int:
        return sum([obj.width for obj in self.children]) + 2

    @property
    def height(self) -> int:
        return sum([obj.height for obj in self.children]) + 2

    def align_content(self):
        pass

    def draw(self, console: tcod.console.Console) -> None:
        console.draw_frame(x=self.x, y=self.y, width=self.width, height=self.height)
        self.align_content()
        for obj in self.children:
            obj.draw(console)