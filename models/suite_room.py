from models.room import Room
from db import conn, cursor  # connexion globale à PostgreSQL

class SuiteRoom(Room):
    def __init__(self, room_number):
        # Appelle le constructeur de Room
        super().__init__(room_id=None, room_number=room_number, room_type="Suite", price=300, is_booked=False)

    # Méthode pour sauvegarder dans la base (héritée de Room)
    # Tu peux utiliser directement room.save_to_db()
