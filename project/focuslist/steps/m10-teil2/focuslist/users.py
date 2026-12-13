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


def list_users(path):
    return load_users(path)


def get_user(path, name):
    return find_user(path, name)


def get_active_user(path, name):
    user = find_user(path, name)
    return user if user and user["active"] else None


def authenticate(path, name, password):
    """Gibt den Benutzer zurück, wenn Name und Passwort stimmen und das Konto aktiv ist."""
    user = get_active_user(path, name)
    correct = check_password_hash(user["password_hash"] if user else DUMMY_HASH, password or "")
    return user if user and correct else None


def is_last_admin(path, name):
    admins = [u["name"] for u in load_users(path) if u["role"] == "admin" and u["active"]]
    return admins == [name]


def update_user(path, name, **changes):
    """Ändert Rolle oder Status. Gibt eine Fehlermeldung zurück oder None."""
    if changes.get("role", "admin") not in ROLES:
        return "Die Rolle muss admin oder member sein."
    loses_admin = changes.get("role") == "member" or changes.get("active") is False
    if loses_admin and is_last_admin(path, name):
        return "Der letzte aktive Admin bleibt Admin."
    save_users(path, [u | changes if u["name"] == name else u for u in load_users(path)])
    return None
