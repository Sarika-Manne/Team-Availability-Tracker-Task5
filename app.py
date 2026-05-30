from flask import Flask, render_template, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS team (
        id INTEGER PRIMARY KEY,
        name TEXT,
        role TEXT,
        available INTEGER
    )
    ''')

    members = [
        (1, 'Alex Rivers', 'Senior Developer', 1),
        (2, 'Samantha Chen', 'UX Designer', 0),
        (3, 'Jordan Taylor', 'Project Manager', 1),
        (4, 'Maria Garcia', 'Marketing Lead', 0)
    ]

    for member in members:
        cur.execute(
            "INSERT OR IGNORE INTO team VALUES (?, ?, ?, ?)",
            member
        )

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM team")
    members = cur.fetchall()

    conn.close()

    return render_template('index.html', members=members)

@app.route('/toggle/<int:id>')
def toggle(id):
    conn = sqlite3.connect('team.db')
    cur = conn.cursor()

    cur.execute(
        "UPDATE team SET available = NOT available WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)