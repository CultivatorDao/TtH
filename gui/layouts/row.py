from gui.general.gui_object import GuiObject


class Row(GuiObject):

    @property
    def width(self):
        return sum([obj.width for obj in self.content]) + len(self.content) + 1

    @property
    def height(self):
        return max([obj.height for obj in self.content]) + 2

    def align_content(self):
        next_x = self.x + 1
        next_y = self.y + 1
        for obj in self.content:
            obj.x = next_x
            obj.y = next_y
            if hasattr(obj, "align_content"):
                obj.align_content()
            next_x += obj.width + 1
