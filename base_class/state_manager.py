from state.base_state import Push, Pop, Reset, StateResult


class StateManager:

    def __init__(self):
        self.states_stack = []

    @property
    def current_state(self):
        return self.states_stack[-1]

    def set_initial_state(self, state):
        self.states_stack.append(state)

    def display_state(self, console):
        self.current_state.display(console)

    def handle_event(self, event):
        state_result = self.current_state.perform(event)
        self.apply_state(state_result)

    def apply_state(self, result: StateResult):
        match result:
            case Pop():
                self.states_stack.pop()
            case Push(state=state):
                self.states_stack.append(state)
            case Reset(state=state):
                self.states_stack.clear()
                self.states_stack.append(state)
            case None:
                pass
            case _:
                raise TypeError(result)

