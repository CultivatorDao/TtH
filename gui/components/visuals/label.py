from gui.general.gui_object import GuiObject


class Label(GuiObject):

    def __init__(self, title, x=0, y=0):
        super().__init__(x, y)

        self.title = title

    @property
    def width(self) -> int:
        return len(self.title)

    @property
    def height(self):
        return 1

    def draw(self, console):
        console.print(x=self.x, y=self.y, string=self.title)