from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# Database connection
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn


# Create database table
def init_db():
    conn = get_db_connection()

    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT
        )
    ''')

    conn.commit()
    conn.close()


# Home page
@app.route('/', methods=['GET', 'POST'])
def index():

    conn = get_db_connection()

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']

        conn.execute(
            'INSERT INTO users (name, email) VALUES (?, ?)',
            (name, email)
        )

        conn.commit()

        conn.close()

        return redirect('/')

    users = conn.execute(
        'SELECT * FROM users'
    ).fetchall()

    conn.close()

    return render_template('index.html', users=users)


if __name__ == '__main__':

    init_db()

    app.run(debug=True)