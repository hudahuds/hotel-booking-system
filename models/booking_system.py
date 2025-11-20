from models.room import Room
from models.customer import Customer

class BookingSystem:
    def __init__(self):
        self.__rooms = []      # liste privée des chambres
        self.__customers = []  # liste privée des clients

    # Ajouter une chambre
    def add_room(self, room: Room):
        self.__rooms.append(room)

    # Ajouter un client
    def add_customer(self, customer: Customer):
        self.__customers.append(customer)

    # Réserver une chambre
    def book_room(self, customer_name, room_number):
        # Chercher la chambre
        for room in self.__rooms:
            if room.room_number == room_number:
                if room.book_room():
                    return f"Réservation de la chambre {room_number} pour {customer_name} réussie !"
                else:
                    return f"Chambre {room_number} déjà réservée."
        return f"Chambre {room_number} non trouvée."

    # Annuler une réservation
    def cancel_booking(self, room_number):
        for room in self.__rooms:
            if room.room_number == room_number:
                if room.vacate_room():
                    return f"Réservation de la chambre {room_number} annulée."
                else:
                    return f"Chambre {room_number} n'était pas réservée."
        return f"Chambre {room_number} non trouvée."

    # Afficher chambres disponibles
    def show_available_rooms(self):
        available = [room.room_details() for room in self.__rooms if not room.is_booked]
        return available if available else "Aucune chambre disponible."