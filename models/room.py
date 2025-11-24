class Room:
    def __init__(self, room_number, room_type, price):
        self.room_number = room_number
        self.room_type = room_type
        self.price = price
        self.is_booked = False  # par défaut, la chambre n'est pas réservée

    def book_room(self):
        # Réserver la chambre si elle n'est pas déjà réservée
        if self.is_booked: #si =true 
            return False
        self.is_booked = True # else si elle est deja reservè on retourne false si elle n'est pas reservè on la reserve comme si ya un else ici 
        return True

    def vacate_room(self):
        """Libérer la chambre si elle était réservée"""
        if not self.is_booked:
            return False
        self.is_booked = False
        return True

    def room_details(self):
        """Afficher les détails de la chambre"""
        status = "Réservée" if self.is_booked else "Disponible"
        return f"Chambre {self.room_number} ({self.room_type}) - {self.price}$ - {status}"

import psycopg2

try:
    conn = psycopg2.connect(
        dbname="hotel_reservation",
        user="postgres",
        password="TON_MOT_DE_PASSE",
        host="localhost",
        port="5432"
    )
    print("Connexion réussie !")
except Exception as e:
    print("Erreur :", e)

python test_db.py
