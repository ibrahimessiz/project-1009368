import secrets
import sqlite3

from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

from helpers import get_db, is_empty, passwords_match

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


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