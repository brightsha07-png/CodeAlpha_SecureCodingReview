
import os
import hashlib
import hmac
import secrets

USERNAME = os.environ.get("APP_USERNAME", "admin")
PASSWORD = os.environ.get("APP_PASSWORD", "ChangeMe123!")

# Generate a unique salt
SALT = secrets.token_bytes(16)

# Secure password hashing
PASSWORD_HASH = hashlib.pbkdf2_hmac(
    "sha256",
    PASSWORD.encode(),
    SALT,
    600000
)

MAX_ATTEMPTS = 3


def login():
    attempts = 0

    while attempts < MAX_ATTEMPTS:
        username = input("Enter username: ")
        password = input("Enter password: ")

        entered_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            SALT,
            600000
        )

        if username == USERNAME and hmac.compare_digest(
            entered_hash, PASSWORD_HASH
        ):
            print("Login successful!")
            return

        attempts += 1
        print("Invalid username or password.")

    print("Too many failed attempts. Login blocked.")


login()
