from models.room import Room

class DeluxeRoom(Room):
    def __init__(self, room_number):
        super().__init__(room_number, "Deluxe", 120)
