import tcod.console
import tcod.context
import tcod.event
import tcod.tileset

from gui.layouts.row import Row
from gui.layouts.column import Column

WIDTH, HEIGHT = 140, 60


class Container:

    def __init__(self, content, x=0, y=0, width=0, height=0):
        self.x = x
        self.y = y

        self.vertical = True
        self.horizontal = True

        self.__width = width
        self.__height = height

        self.content = content

    @property
    def width(self):
        if self.__width:
            return self.__width
        else:
            return (sum([obj.width for obj in self.content]) + len(self.content) + 1) * self.horizontal \
                + (max([obj.height for obj in self.content]) + 2) * (not self.horizontal)

    @property
    def height(self):
        if self.__height:
            return self.__height
        else:
            return (sum([obj.height for obj in self.content]) + len(self.content) + 1) * self.vertical \
                + (max([obj.height for obj in self.content]) + 2) * (not self.vertical)

    def align_content(self):
        next_x = self.x + 1
        next_y = self.y + 1
        for obj in self.content:
            obj.x = next_x
            obj.y = next_y
            if hasattr(obj, "align_content"):
                obj.align_content()
            if self.horizontal and self.vertical or self.horizontal:
                next_x += obj.width + 1
            elif self.vertical and not self.horizontal:
                next_y += obj.height + 1

    def draw(self, console):
        console.draw_frame(x=self.x, y=self.y, width=self.width, height=self.height)
        for obj in self.content:
            obj.draw(console)


# class Row:
#
#     def __init__(self, content, x=0, y=0):
#         self.x = x
#         self.y = y
#
#         self.content = content
#         self.align_content()
#
#     @property
#     def width(self):
#         return sum([obj.width for obj in self.content]) + len(self.content) + 1
#
#     @property
#     def height(self):
#         return max([obj.height for obj in self.content]) + 2
#
#     def align_content(self):
#         next_x = self.x + 1
#         next_y = self.y + 1
#         for obj in self.content:
#             obj.x = next_x
#             obj.y = next_y
#             if hasattr(obj, "align_content"):
#                 obj.align_content()
#             next_x += obj.width + 1
#
#     def draw(self, console):
#         console.draw_frame(x=self.x, y=self.y, width=self.width, height=self.height)
#         for obj in self.content:
#             obj.draw(console)


# class Column:
#
#     def __init__(self, content, x=0, y=0):
#         self.x = x
#         self.y = y
#
#         self.content = content
#         self.align_content()
#
#     @property
#     def width(self):
#         return max([obj.width for obj in self.content]) + 2
#
#     @property
#     def height(self):
#         return sum([obj.height for obj in self.content]) + len(self.content) + 1
#
#     def align_content(self):
#         next_x = self.x + 1
#         next_y = self.y + 1
#         for obj in self.content:
#             obj.x = next_x
#             obj.y = next_y
#             if hasattr(obj, "align_content"):
#                 obj.align_content()
#             next_y += obj.height + 1
#
#     def draw(self, console):
#         console.draw_frame(x=self.x, y=self.y, width=self.width, height=self.height)
#         for obj in self.content:
#             obj.draw(console)


class Label:

    def __init__(self, title):
        self.x = 0
        self.y = 0

        self.title = title

    @property
    def width(self) -> int:
        return len(self.title)

    @property
    def height(self):
        return 1

    def draw(self, console):
        console.print(x=self.x, y=self.y, string=self.title)


a = Label(title="Hell")
c = Row(x=0, y=0, content=[
    Label("sas"),
    Label("ssas"),
    Column(content=[
        Label("Jaja"),
        Label("Jaja"),
        Label("Jaja"),
    ]),
])
r = Column(x=0, y=0, content=[
    Label("Hi"),
    Label("Hui"),
    Label("Haha"),
    Label("Goida"),
    c,
    Row(x=0, y=0, content=[
        Label("Goi")
    ])
])

cont = Container(
    content=[
        r,
    ]
)


def main():
    tileset = tcod.tileset.load_tilesheet(
        "dejavu10x10_gs_tc.png", 32, 8, tcod.tileset.CHARMAP_TCOD
    )

    console = tcod.console.Console(WIDTH, HEIGHT, order="F")

    with tcod.context.new(
            columns=console.width, rows=console.height, tileset=tileset
    ) as context:

        while True:
            console.clear()
            cont.draw(console)
            # c.draw(console)
            context.present(console)

            for event in tcod.event.wait():
                context.convert_event(event)  # Sets tile coordinates for mouse events.
                # print(event)  # Print event names and attributes.
                if isinstance(event, tcod.event.Quit):
                    raise SystemExit()


if __name__ == "__main__":
    main()
