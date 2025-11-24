import psycopg2

# Connexion PostgreSQL
conn = psycopg2.connect(
    dbname="hotel_reservation",
    user="postgres",
    password="123",
    host="localhost",
    port="5432"
)
cursor = conn.cursor()

print("Connexion réussie !")


