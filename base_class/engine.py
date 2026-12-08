import tcod.context

from base_class.input_handler import InputHandler
from base_class.save_manager import SaveManager
from base_class.state_manager import StateManager
from state.adventure_state import AdventureState

from world.world import World
from entities.mobs import Character

# TODO: Add doc-strings and comment everywhere if they needed.


class Engine:

    WIDTH, HEIGHT = 720, 480  # Window pixel resolution (when not maximized.)
    FLAGS = tcod.context.SDL_WINDOW_RESIZABLE | tcod.context.SDL_WINDOW_MAXIMIZED

    VIEWPORT_WIDTH, VIEWPORT_HEIGHT = 240, 60
    INITIAL_WORLD_SIZE = 5
    LOAD_DISTANCE = 2
    RENDERING_DISTANCE = LOAD_DISTANCE * 2 + 1

    def __init__(self):
        self.character = Character()
        self.world = World(engine=self)

        self.state_manager = StateManager()
        self.save_manager = None
        self.input_handler = None

        self.__initialize()

        self.is_on = True

    def __initialize(self, engine=None):
        data = self if not engine else engine

        self.save_manager = SaveManager(engine=data)
        self.input_handler = InputHandler(engine=data)

    def load(self):
        data: Engine = self.save_manager.load()

        self.character = data.character
        self.world = World(engine=data)

        self.__initialize(engine=data)

    def save(self):
        self.save_manager.save()

    def exit(self):
        self.is_on = False

    def main(self):
        with tcod.context.new(  # New window with pixel resolution of width×height.
                width=self.WIDTH, height=self.HEIGHT, sdl_window_flags=self.FLAGS
        ) as context:
            console = context.new_console(order="F")  # Console size based on window resolution and tile size.
            self.state_manager.set_initial_state(AdventureState(self))
            while self.is_on:
                self.state_manager.display_state(console)
                context.present(console, integer_scaling=True)

                comm = self.input_handler.get_command(context)
                self.state_manager.handle_event(comm)

    def run(self):
        self.main()


eng = Engine()

if __name__ == "__main__":
    eng.run()
