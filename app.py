from flask import Flask, render_template, request, redirect
from db import connect_db

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")


@app.route('/signup', methods=['GET','POST'])
def signup():

    if request.method == "POST":

        name = request.form['name']
        username = request.form['username']
        password = request.form['password']

        conn = connect_db()
        cursor = conn.cursor()

        query = """
        INSERT INTO users(name,username,password,role)
        VALUES(%s,%s,%s,'user')
        """

        cursor.execute(query,(name,username,password))
        conn.commit()

        return redirect("/login")

    return render_template("signup.html")


@app.route('/login', methods=['GET','POST'])
def login():

    if request.method == "POST":

        username = request.form['username']
        password = request.form['password']

        conn = connect_db()
        cursor = conn.cursor()

        query = "SELECT role FROM users WHERE username=%s AND password=%s"

        cursor.execute(query,(username,password))

        user = cursor.fetchone()

        if user:

            if user[0] == "admin":
                return redirect("/admin")

            else:
                return redirect("/user")

    return render_template("login.html")


@app.route('/admin')
def admin():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    cursor.execute("SELECT name,username FROM users WHERE role='user'")
    users = cursor.fetchall()

    return render_template("admin_dashboard.html",books=books,users=users)


@app.route('/user')
def user():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    return render_template("user_dashboard.html",books=books)
@app.route('/search', methods=['POST'])
def search():

    keyword = request.form['keyword']

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    SELECT * FROM books
    WHERE title LIKE %s OR author LIKE %s OR category LIKE %s
    """

    value = ("%" + keyword + "%", "%" + keyword + "%", "%" + keyword + "%")

    cursor.execute(query,value)

    books = cursor.fetchall()

    return render_template("user_dashboard.html",books=books)


@app.route('/add_book', methods=['POST'])
def add_book():

    title = request.form['title']
    author = request.form['author']
    category = request.form['category']
    quantity = request.form['quantity']

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    INSERT INTO books(title,author,category,quantity)
    VALUES(%s,%s,%s,%s)
    """

    cursor.execute(query,(title,author,category,quantity))
    conn.commit()

    return redirect("/admin")


@app.route('/issue/<int:book_id>')
def issue(book_id):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    INSERT INTO issued_books(username,book_id,issue_date)
    VALUES('test_user',%s,CURDATE())
    """

    cursor.execute(query,(book_id,))
    conn.commit()

    return redirect("/user")


@app.route('/return/<int:book_id>')
def return_book(book_id):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
    UPDATE issued_books
    SET return_date = CURDATE()
    WHERE book_id=%s AND return_date IS NULL
    """

    cursor.execute(query,(book_id,))
    conn.commit()

    return redirect("/user")
@app.route('/recommend/<int:book_id>')
def recommend(book_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT category FROM books WHERE id=%s",(book_id,))
    category = cursor.fetchone()[0]

    query = "SELECT * FROM books WHERE category=%s"

    cursor.execute(query,(category,))
    books = cursor.fetchall()

    return render_template("recommend.html",books=books)


if __name__ == "__main__":
    app.run(debug=True)