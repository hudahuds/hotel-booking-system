from models.standard_room import StandardRoom
from models.room import Room


if __name__ == "__main__":
    # Créer une chambre
    room1 = Room(101, "Standard", 50)

    # Afficher les détails
    print(room1.room_details())

    # Réserver la chambre
    room1.book_room()
    print("Après réservation :")
    print(room1.room_details())

    # Libérer la chambre
    room1.vacate_room()
    print("Après libération :")
    print(room1.room_details())



from models.deluxe_room import DeluxeRoom
from models.suite_room import SuiteRoom

if __name__ == "__main__":
    # Créer plusieurs chambres
    rooms = [
        StandardRoom(101),
        DeluxeRoom(201),
        SuiteRoom(301)
    ]

    # Afficher les détails de chaque chambre
    for r in rooms:
        print(r.room_details())

from models.standard_room import StandardRoom
from models.deluxe_room import DeluxeRoom
from models.suite_room import SuiteRoom
from models.customer import Customer
from models.booking_system import BookingSystem

if __name__ == "__main__":
    # Créer le système de réservation
    system = BookingSystem()

    # Ajouter des chambres
    system.add_room(StandardRoom(101))
    system.add_room(DeluxeRoom(201))
    system.add_room(SuiteRoom(301))

    # Ajouter des clients
    system.add_customer(Customer("Ahmed", "0555123456"))
    system.add_customer(Customer("Sofia", "0555987654"))

    # Afficher chambres disponibles
    print("Chambres disponibles :")
    for room in system.show_available_rooms():
        print(room)

    # Réserver une chambre pour Ahmed
    print("\n" + system.book_room("Ahmed", 201))

    # Afficher chambres disponibles après réservation
    print("\nChambres disponibles après réservation :")
    for room in system.show_available_rooms():
        print(room)

    # Annuler la réservation
    print("\n" + system.cancel_booking(201))

    # Afficher chambres disponibles après annulation
    print("\nChambres disponibles après annulation :")
    for room in system.show_available_rooms():
        print(room)
