
import sqlite3
import hashlib
import secrets
import hmac
import re

DB_NAME = "users.db"
ITERATIONS = 600000


def initialize_database():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL
            )
        """)


def validate_username(username):
    return bool(re.fullmatch(r"[A-Za-z0-9_]{3,30}", username))


def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        ITERATIONS
    ).hex()


def register_user(username, password):
    if not validate_username(username):
        print("Invalid username format")
        return

    if len(password) < 8:
        print("Password must contain at least 8 characters")
        return

    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:
        with sqlite3.connect(DB_NAME) as conn:
            conn.execute(
                "INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)",
                (username, password_hash, salt)
            )
        print("Registration successful")

    except sqlite3.IntegrityError:
        print("Username already exists")

    except sqlite3.Error:
        print("Registration failed due to a database error")


def login_user(username, password):
    if not validate_username(username):
        print("Invalid credentials")
        return

    try:
        with sqlite3.connect(DB_NAME) as conn:
            user = conn.execute(
                "SELECT password_hash, salt FROM users WHERE username = ?",
                (username,)
            ).fetchone()

        if user:
            stored_hash, salt = user
            entered_hash = hash_password(password, salt)

            if hmac.compare_digest(stored_hash, entered_hash):
                print("Login successful")
                return

        print("Invalid credentials")

    except sqlite3.Error:
        print("Login failed due to a database error")


def main():
    initialize_database()

    print("Secure User Authentication System")
    print("1. Register")
    print("2. Login")

    choice = input("Enter choice: ").strip()
    username = input("Username: ").strip()
    password = input("Password: ")

    if choice == "1":
        register_user(username, password)
    elif choice == "2":
        login_user(username, password)
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()
