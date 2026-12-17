from gui.layouts.layout import Layout


class Column(Layout):

    @property
    def width(self):
        return max([obj.width for obj in self.children]) + 2

    @property
    def height(self):
        return sum([obj.height for obj in self.children]) + len(self.children) + 1

    def align_content(self):
        next_x = self.x + 1
        next_y = self.y + 1
        for obj in self.children:
            obj.x = next_x
            obj.y = next_y
            if hasattr(obj, "align_content"):
                obj.align_content()
            next_y += obj.height + 1
