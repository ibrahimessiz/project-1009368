import os
import secrets
import sqlite3

from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

from helpers import get_db, is_empty, passwords_match, login_required

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


# Create the database on the first run
if not os.path.exists("elections.db"):
    db = get_db()
    db.executescript(open("schema.sql").read())
    db.close()


@app.route("/")
def index():
    return "Online Election System"


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        confirmation = request.form["confirmation"]

        if is_empty(username) or is_empty(password):
            return "Missing username or password", 400

        if not passwords_match(password, confirmation):
            return "Passwords do not match", 400

        hashed_password = generate_password_hash(password)
        db = get_db()
        try:
            db.execute("INSERT INTO users (username, hash) VALUES (?, ?)",
                       (username, hashed_password))
            db.commit()
        except sqlite3.IntegrityError:
            return "Username already exists", 400
        finally:
            db.close()

        return redirect("/")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        user = db.execute("SELECT id, hash FROM users WHERE username = ?",
                          (username,)).fetchone()
        db.close()

        if user is None or not check_password_hash(user[1], password):
            return "Wrong username or password", 400

        session["user_id"] = user[0]
        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")




@app.route("/elections/new", methods=["GET", "POST"])
@login_required
def new_election():
    if request.method == "POST":
        title = request.form["title"]

        if is_empty(title):
            return "Missing election title", 400

        db = get_db()
        db.execute("INSERT INTO elections (title, user_id) VALUES (?, ?)",
                   (title, session["user_id"]))
        db.commit()
        db.close()
        return redirect("/elections")

    return render_template("new_election.html")


@app.route("/elections")
def elections():
    db = get_db()
    rows = db.execute("SELECT id, title, status FROM elections").fetchall()
    db.close()
    return render_template("elections.html", elections=rows)