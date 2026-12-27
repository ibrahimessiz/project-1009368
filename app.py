import sqlite3

from flask import Flask, render_template, request, redirect
from werkzeug.security import generate_password_hash

app = Flask(__name__)


@app.route("/")
def index():
    return "Online Election System"
    

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        confirmation = request.form["confirmation"]

        if not username or not password:
            return "Missing username or password", 400

        if password != confirmation:
            return "Passwords do not match", 400

        hashed_password = generate_password_hash(password)
        db = sqlite3.connect("elections.db")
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
