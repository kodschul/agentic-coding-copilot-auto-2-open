"""Service: Benutzer, Rollen und Passwörter."""
import re

from werkzeug.security import check_password_hash, generate_password_hash

from .store import find_user, load_users, save_users

ROLES = ("admin", "member")
NAME_PATTERN = re.compile(r"[a-z0-9._-]{3,30}")
MIN_PASSWORD = 10
# Vergleichswert für unbekannte Namen: die Antwort dauert dann gleich lang
DUMMY_HASH = generate_password_hash("kein-konto")


def validate(path, name, password, role):
    errors = []
    if not NAME_PATTERN.fullmatch(name or ""):
        errors.append("Der Name braucht 3 bis 30 Zeichen: a-z, 0-9, Punkt, Minus, Unterstrich.")
    elif find_user(path, name):
        errors.append("Der Name ist schon vergeben.")
    if len(password or "") < MIN_PASSWORD:
        errors.append(f"Das Passwort braucht mindestens {MIN_PASSWORD} Zeichen.")
    if role not in ROLES:
        errors.append("Die Rolle muss admin oder member sein.")
    return errors


def add_user(path, name, password, role):
    user = {"name": name, "role": role, "active": True, "password_hash": generate_password_hash(password)}
    save_users(path, load_users(path) + [user])
    return user


def get_active_user(path, name):
    user = find_user(path, name)
    return user if user and user["active"] else None


def authenticate(path, name, password):
    """Gibt den Benutzer zurück, wenn Name und Passwort stimmen und das Konto aktiv ist."""
    user = get_active_user(path, name)
    correct = check_password_hash(user["password_hash"] if user else DUMMY_HASH, password or "")
    return user if user and correct else None
