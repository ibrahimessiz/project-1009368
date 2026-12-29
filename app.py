import os
import secrets
import sqlite3

from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash

from helpers import get_db, is_empty, passwords_match, login_required, run_off, selection_sort

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)


# Create the database on the first run
if not os.path.exists("elections.db"):
    db = get_db()
    db.executescript(open("schema.sql").read())
    db.close()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        confirmation = request.form["confirmation"]

        if is_empty(username) or is_empty(password):
            return render_template("error.html", error="Missing username or password"), 400

        if not passwords_match(password, confirmation):
            return render_template("error.html", error="Passwords do not match"), 400

        hashed_password = generate_password_hash(password)
        db = get_db()
        try:
            db.execute("INSERT INTO users (username, hash) VALUES (?, ?)",
                       (username, hashed_password))
            db.commit()
        except sqlite3.IntegrityError:
            return render_template("error.html", error="Username already exists"), 400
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
            return render_template("error.html", error="Wrong username or password"), 400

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
            return render_template("error.html", error="Missing election title"), 400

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


@app.route("/elections/<int:election_id>/edit", methods=["GET", "POST"])
@login_required
def edit_election(election_id):
    db = get_db()
    election = db.execute("SELECT id, title FROM elections WHERE id = ? AND user_id = ?",
                          (election_id, session["user_id"])).fetchone()
    if election is None:
        db.close()
        return render_template("error.html", error="Election not found"), 404

    if request.method == "POST":
        title = request.form["title"]
        if is_empty(title):
            db.close()
            return render_template("error.html", error="Missing election title"), 400
        db.execute("UPDATE elections SET title = ? WHERE id = ?", (title, election_id))
        db.commit()
        db.close()
        return redirect("/elections")

    db.close()
    return render_template("edit_election.html", election=election)


@app.route("/elections/<int:election_id>/delete", methods=["POST"])
@login_required
def delete_election(election_id):
    db = get_db()
    election = db.execute("SELECT id FROM elections WHERE id = ? AND user_id = ?",
                          (election_id, session["user_id"])).fetchone()
    if election is None:
        db.close()
        return render_template("error.html", error="Election not found"), 404

    db.execute("DELETE FROM ballots WHERE election_id = ?", (election_id,))
    db.execute("DELETE FROM candidates WHERE election_id = ?", (election_id,))
    db.execute("DELETE FROM elections WHERE id = ?", (election_id,))
    db.commit()
    db.close()
    return redirect("/elections")


@app.route("/elections/<int:election_id>/candidates", methods=["GET", "POST"])
@login_required
def candidates(election_id):
    db = get_db()
    election = db.execute("SELECT id, title FROM elections WHERE id = ? AND user_id = ?",
                          (election_id, session["user_id"])).fetchone()
    if election is None:
        db.close()
        return render_template("error.html", error="Election not found"), 404

    if request.method == "POST":
        name = request.form["name"]
        if is_empty(name):
            db.close()
            return render_template("error.html", error="Missing candidate name"), 400
        db.execute("INSERT INTO candidates (name, election_id) VALUES (?, ?)",
                   (name, election_id))
        db.commit()

    rows = db.execute("SELECT id, name FROM candidates WHERE election_id = ?",
                      (election_id,)).fetchall()
    db.close()
    return render_template("candidates.html", election=election, candidates=rows)


@app.route("/elections/<int:election_id>/vote", methods=["GET", "POST"])
@login_required
def vote(election_id):
    db = get_db()
    election = db.execute("SELECT id, title FROM elections WHERE id = ?",
                          (election_id,)).fetchone()
    if election is None:
        db.close()
        return render_template("error.html", error="Election not found"), 404

    rows = db.execute("SELECT id, name FROM candidates WHERE election_id = ?",
                      (election_id,)).fetchall()

    if request.method == "POST":
        # one vote per user in each election
        old_vote = db.execute("SELECT id FROM ballots WHERE user_id = ? AND election_id = ?",
                              (session["user_id"], election_id)).fetchone()
        if old_vote is not None:
            db.close()
            return render_template("error.html", error="You have already voted"), 400

        ranks = []
        for candidate in rows:
            rank = request.form.get(f"rank_{candidate[0]}")
            ranks.append(rank)

        # every candidate needs a different rank
        if len(set(ranks)) != len(ranks):
            db.close()
            return render_template("error.html", error="Each candidate must be assigned a unique rank"), 400

        for candidate in rows:
            rank = request.form.get(f"rank_{candidate[0]}")
            db.execute("INSERT INTO ballots (user_id, election_id, candidate_id, preference) VALUES (?, ?, ?, ?)",
                       (session["user_id"], election_id, candidate[0], rank))
        db.commit()
        db.close()
        return redirect("/elections")

    db.close()
    return render_template("vote.html", election=election, candidates=rows)


@app.route("/elections/<int:election_id>/results")
@login_required
def results(election_id):
    db = get_db()
    election = db.execute("SELECT id, title FROM elections WHERE id = ?",
                          (election_id,)).fetchone()
    if election is None:
        db.close()
        return render_template("error.html", error="Election not found"), 404

    votes = db.execute("SELECT user_id, candidate_id FROM ballots WHERE election_id = ? ORDER BY user_id, preference",
                       (election_id,)).fetchall()
    rows = db.execute("SELECT id, name FROM candidates WHERE election_id = ?",
                      (election_id,)).fetchall()
    db.close()

    # one ranked list per voter
    grouped = {}
    for user_id, candidate_id in votes:
        grouped.setdefault(user_id, []).append(candidate_id)
    ballots = list(grouped.values())

    candidate_ids = [candidate[0] for candidate in rows]
    rounds = run_off(ballots, candidate_ids)
    names = {candidate[0]: candidate[1] for candidate in rows}
    table = []
    for counts in rounds:
        result = [(names[number], total) for number, total in counts.items()]
        table.append(selection_sort(result))

    winner = "No winner"
    last = table[-1]
    if last and last[0][1] > len(ballots) / 2:
        winner = last[0][0]

    return render_template("results.html", election=election, rounds=table, winner=winner)


@app.route("/stats")
@login_required
def stats():
    db = get_db()
    rows = db.execute("""
        SELECT elections.title, COUNT(DISTINCT ballots.user_id)
        FROM elections
        LEFT JOIN ballots ON ballots.election_id = elections.id
        GROUP BY elections.id
    """).fetchall()
    db.close()
    return render_template("stats.html", rows=rows) 