class Command:

    def __init__(self, key="", name=None, command=None, dialogue=None, is_hidden=False):
        self.is_hidden = is_hidden
        self.dialogue = dialogue
        self.key = key
        self.name = name
        self.__command = command

    def __str__(self):
        return f"[{self.key}]{self.name}"

    @property
    def string(self):
        return f"[{self.key.upper()}]{self.name}"

    @property
    def length(self):
        return len(self.string)

    @staticmethod
    def from_array(data):
        command = Command()
        command.key = data[0]
        command.name = data[1]
        command.__command = data[2]
        if len(data) > 3:
            command.is_hidden = data[-1]

        return command

    def execute(self):
        if self.__command:
            return self.__command()
        return None
