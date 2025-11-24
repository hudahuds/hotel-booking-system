import psycopg2
from db import conn, cursor  # connexion PostgreSQL centrale

class Room:
    def __init__(self, room_id, room_number, room_type, price, is_booked=False):
        self.room_id = room_id
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self.is_booked = is_booked

    # Ajouter la chambre à la base (évite les doublons)
def save_to_db(self):
    # Vérifier si la chambre existe déjà
    cursor.execute("SELECT room_id FROM rooms WHERE room_number = %s", (self.room_number,))
    result = cursor.fetchone()
    if result:
        self.room_id = result[0]
        print(f"Chambre {self.room_number} existe déjà avec ID {self.room_id}.")
        return  # ne rien faire si déjà présente

    # Sinon, insertion
    cursor.execute(
        "INSERT INTO rooms (room_number, room_type, price, is_booked) VALUES (%s, %s, %s, %s) RETURNING room_id",
        (self.room_number, self.room_type, self.price, self.is_booked)
    )
    self.room_id = cursor.fetchone()[0]  # récupérer l'ID AVANT le commit
    conn.commit()  # commit après fetchone
    print(f"Chambre {self.room_number} ajoutée avec succès dans la base.")


    # Réserver la chambre
    def book_room(self):
        if self.is_booked:
            return False
        cursor.execute("UPDATE rooms SET is_booked = TRUE WHERE room_id = %s", (self.room_id,))
        conn.commit()
        self.is_booked = True
        return True

    # Libérer la chambre
    def vacate_room(self):
        if not self.is_booked:
            return False
        cursor.execute("UPDATE rooms SET is_booked = FALSE WHERE room_id = %s", (self.room_id,))
        conn.commit()
        self.is_booked = False
        return True

    # Afficher les détails
    def room_details(self):
        status = "Réservée" if self.is_booked else "Disponible"
        return f"Chambre {self.room_number} ({self.room_type}) - {self.price}$ - {status}"

    # Récupérer toutes les chambres disponibles
    @staticmethod
    def get_available_rooms():
        cursor.execute("SELECT room_id, room_number, room_type, price, is_booked FROM rooms WHERE is_booked = FALSE")
        rooms = cursor.fetchall()
        return [Room(r[0], r[1], r[2], r[3], r[4]) for r in rooms]
