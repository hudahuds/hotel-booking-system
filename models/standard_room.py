from models.room import Room
from db import conn, cursor  # connexion globale à PostgreSQL

class StandardRoom(Room):
    def __init__(self, room_number):
        # Appelle le constructeur de Room
        super().__init__(room_id=None, room_number=room_number, room_type="Standard", price=50, is_booked=False)

    # Méthode save_to_db() héritée de Room permet d'ajouter automatiquement dans PostgreSQL
