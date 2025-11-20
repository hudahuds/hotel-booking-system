from models.room import Room
class StandardRoom(Room):
    def __init__(self,room_number):
        super().__init__(room_number,"Standard",50)  # On appelle le constructeur de la classe mère Room /On fixe le room_type à "Standard" et le price à 50.

