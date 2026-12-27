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