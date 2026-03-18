import mysql.connector

def connect_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="sha321anu_123",
        database="library_database"
)
    return conn