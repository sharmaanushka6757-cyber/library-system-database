from db import connect_db

def recommend_books(category):

    conn = connect_db()
    cursor = conn.cursor()

    query = "SELECT title FROM books WHERE category=%s"

    cursor.execute(query,(category,))

    return cursor.fetchall()