from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

# Create database
def init_db():

    conn = sqlite3.connect('team.db')

    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            available INTEGER
        )
    ''')

    # Insert default users
    cursor.execute("SELECT COUNT(*) FROM users")

    count = cursor.fetchone()[0]

    if count == 0:

        users = [
            ('Gayathri', 1),
            ('Arun', 0),
            ('Priya', 1),
            ('Kumar', 0)
        ]

        cursor.executemany(
            'INSERT INTO users (name, available) VALUES (?, ?)',
            users
        )

    conn.commit()

    conn.close()


# Home page
@app.route('/')
def home():

    return render_template('index.html')


# Get users
@app.route('/get_users')
def get_users():

    conn = sqlite3.connect('team.db')

    cursor = conn.cursor()

    cursor.execute('SELECT * FROM users')

    users = cursor.fetchall()

    conn.close()

    data = []

    for user in users:

        data.append({
            'id': user[0],
            'name': user[1],
            'available': bool(user[2])
        })

    return jsonify(data)


# Toggle availability
@app.route('/toggle/<int:user_id>', methods=['POST'])
def toggle(user_id):

    conn = sqlite3.connect('team.db')

    cursor = conn.cursor()

    cursor.execute(
        'SELECT available FROM users WHERE id=?',
        (user_id,)
    )

    current = cursor.fetchone()[0]

    new_value = 0 if current == 1 else 1

    cursor.execute(
        'UPDATE users SET available=? WHERE id=?',
        (new_value, user_id)
    )

    conn.commit()

    conn.close()

    return jsonify({
        'success': True
    })


if __name__ == '__main__':

    init_db()

    app.run(debug=True)