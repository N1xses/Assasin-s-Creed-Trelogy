from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("assassins_creed.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    db = get_db()
    # Беремо всі ігри для верхнього меню
    sections = db.execute("SELECT * FROM sections").fetchall()
    # Беремо всі записи (персонажі/сюжет)
    posts = db.execute("SELECT * FROM posts").fetchall()
    db.close()
    return render_template('index.html', sections=sections, posts=posts)

if __name__ == '__main__':
    app.run(debug=True)