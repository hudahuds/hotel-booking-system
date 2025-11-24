from models.room import Room
from models.customer import Customer
from db import conn, cursor  # connexion globale

class BookingSystem:

    @staticmethod
    def add_room(room: Room):
        room.save_to_db()
        print(f"Chambre {room.room_number} ajoutée à la base.")

    @staticmethod
    def add_customer(customer: Customer):
        customer.save_to_db()
        print(f"Client {customer.name} ajouté à la base.")

    @staticmethod
    def book_room(customer_id, room_id):
        room = Room(room_id, 0, "", 0)  # on a besoin seulement de l'ID pour book_room()
        if room.book_room():
            cursor.execute(
                "INSERT INTO bookings (customer_id, room_id) VALUES (%s, %s)",
                (customer_id, room_id)
            )
            conn.commit()
            print(f"Réservation effectuée pour le client {customer_id} !")
        else:
            print("Chambre déjà réservée !")

    @staticmethod
    def cancel_booking(room_id):
        room = Room(room_id, 0, "", 0)
        if room.vacate_room():
            cursor.execute(
                "UPDATE bookings SET status='Canceled' WHERE room_id=%s AND status='Active'",
                (room_id,)
            )
            conn.commit()
            print(f"Réservation de la chambre {room_id} annulée !")
        else:
            print("La chambre n'était pas réservée.")

    @staticmethod
    def show_available_rooms():
        rooms = Room.get_available_rooms()
        if not rooms:
            print("Aucune chambre disponible.")
        else:
            for r in rooms:
                print(r.room_details())
