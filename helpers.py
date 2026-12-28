import sqlite3
from functools import wraps

from flask import redirect, session


# Pattern from the Flask documentation and CS50 Finance
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function


def get_db():
    return sqlite3.connect("elections.db")


def is_empty(text):
    return text.strip() == ""


def passwords_match(password, confirmation):
    return password == confirmation


def selection_sort(rows):
    for i in range(len(rows)):
        best_index = i
        for j in range(i + 1, len(rows)):
            if rows[j][1] > rows[best_index][1]:
                best_index = j
        rows[i], rows[best_index] = rows[best_index], rows[i]
    return rows


def count_votes(ballots, remaining):
    counts = {candidate: 0 for candidate in remaining}
    for ballot in ballots:
        for candidate in ballot:
            if candidate in remaining:
                counts[candidate] += 1
                break
    return counts