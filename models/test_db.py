import psycopg2

try:
    conn = psycopg2.connect(
        dbname="hotel_reservation",
        user="postgres",
        password="123",
        host="localhost",
        port="5432"
    )
    print("Connexion réussie !")
except Exception as e:
    print("Erreur :", e)
