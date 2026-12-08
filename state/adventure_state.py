from .base_state import State
from components import PositionComponent


class AdventureState(State):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.name = "Adventure"
        self.world = self.engine.world.map
        self.character_position: PositionComponent = self.engine.character.position
        self.create_commands(
            [
                ["w", "Up", self.travel_up],
                ["a", "Left", self.travel_left],
                ["s", "Down", self.travel_down],
                ["d", "Right", self.travel_right],
                ["e", "menu", self.test]
                # ["k", "Look Around", self.engine.world.map.check_collisions, True],
            ]
        )

    def test(self):
        pass

    def travel_up(self):
        self.world.move(0, -1)

    def travel_down(self):
        self.world.move(0, 1)

    def travel_right(self):
        self.world.move(1, 0)

    def travel_left(self):
        self.world.move(-1, 0)

    def display_actions(self, console):
        print(*self.commands)

    def display_sight(self, console):
        self.world.character_sight(console)

    def display(self, console, *args, **kwargs):
        self.display_sight(console=console)

    def perform(self, action):
        return action.execute()