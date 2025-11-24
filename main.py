# main.py
from models import StandardRoom, DeluxeRoom, SuiteRoom, Customer
from models.booking_system import BookingSystem



# Créer une instance du système de réservation
booking_system = BookingSystem()

def menu():
    while True:
        print("\n=== HOTEL BOOKING SYSTEM ===")
        print("1. Ajouter un client")
        print("2. Ajouter une chambre")
        print("3. Afficher chambres disponibles")
        print("4. Réserver une chambre")
        print("5. Annuler réservation")
        print("0. Quitter")

        choice = input("Choix: ")

        if choice == "1":
            name = input("Nom du client: ")
            phone = input("Téléphone: ")
            client = Customer(name, phone)
            client.save_to_db()  # Sauvegarde dans PostgreSQL
            booking_system.add_customer(client)
            print(f"Client ajouté avec ID {client.customer_id}")

        elif choice == "2":
            room_number = input("Numéro de la chambre: ")
            room_type = input("Type de chambre (Standard/Deluxe/Suite): ").lower()

            if room_type == "standard":
                room = StandardRoom(room_number)
            elif room_type == "deluxe":
                room = DeluxeRoom(room_number)
            elif room_type == "suite":
                room = SuiteRoom(room_number)
            else:
                print("Type de chambre invalide !")
                continue

            room.save_to_db()  # Sauvegarde dans PostgreSQL
            booking_system.add_room(room)
            print(f"Chambre {room.room_number} ajoutée avec succès !")

        elif choice == "3":
            print("\nChambres disponibles :")
            available = booking_system.show_available_rooms()
            if isinstance(available, list):
                for r in available:
                    print(r)
            else:
                print(available)

        elif choice == "4":
            customer_id = int(input("ID du client: "))
            room_id = int(input("ID de la chambre à réserver: "))
            result = booking_system.book_room(customer_id, room_id)
            print(result)

        elif choice == "5":
            room_id = int(input("ID de la chambre à annuler: "))
            result = booking_system.cancel_booking(room_id)
            print(result)

        elif choice == "0":
            print("Au revoir !")
            break

        else:
            print("Choix invalide !")

# Point d'entrée unique
if __name__ == "__main__":
    menu()
