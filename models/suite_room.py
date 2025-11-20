from models.room import Room

class SuiteRoom(Room):
    def __init__(self, room_number):
        super().__init__(room_number, "Suite", 300)
