from db import conn, cursor  # connexion globale à PostgreSQL

import psycopg2

class Customer:
    def __init__(self, name, phone, customer_id=None):
        self.customer_id = customer_id  # id dans la base
        self.name = name
        self.phone = phone

    def customer_details(self):
        return f"Client : {self.name} - Téléphone : {self.phone}"

    def save_to_db(self):
        """Insère le client dans la table customers PostgreSQL"""
        conn = psycopg2.connect(
            dbname="hotel_reservation",
            user="postgres",
            password="123",
            host="localhost",
            port="5432"
        )
        cursor = conn.cursor()

        # Exécution de l'INSERT et récupération de l'ID généré
        cursor.execute(
            "INSERT INTO customers (name, phone) VALUES (%s, %s) RETURNING customer_id",
            (self.name, self.phone)
        )
        self.customer_id = cursor.fetchone()[0]

        conn.commit()
        cursor.close()
        conn.close()
