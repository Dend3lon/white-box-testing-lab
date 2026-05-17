# pyrefly: ignore [missing-import]
import pytest
from auth import authenticate_user


def test_missing_credentials():
    db = {}
    assert authenticate_user("", "pass", db) == "Missing credentials"
    assert authenticate_user("user", "", db) == "Missing credentials"


def test_user_not_found():
    db = {}
    assert authenticate_user("user", "pass", db) == "User not found"


def test_account_locked():
    db = {"user": {"password": "pass", "attempts": 3}}
    assert authenticate_user("user", "pass", db) == "Account locked"


def test_invalid_password():
    db = {"user": {"password": "pass", "attempts": 0}}
    assert authenticate_user("user", "wrong", db) == "Invalid password"
    assert db["user"]["attempts"] == 1


def test_success():
    db = {"user": {"password": "pass", "attempts": 1}}
    assert authenticate_user("user", "pass", db) == "Authenticated"
    assert db["user"]["attempts"] == 0


# --- Додаткові тести для повного покриття ---

def test_missing_both():
    """Обидва поля порожні"""
    db = {}
    assert authenticate_user("", "", db) == "Missing credentials"


def test_missing_username_only():
    """None як username"""
    db = {}
    assert authenticate_user(None, "pass", db) == "Missing credentials"


def test_account_locked_wrong_password():
    """Заблокований акаунт + неправильний пароль"""
    db = {"user": {"password": "pass", "attempts": 5}}
    assert authenticate_user("user", "wrong", db) == "Account locked"


def test_invalid_password_increments():
    """Лічильник спроб збільшується при кожній невдалій спробі"""
    db = {"user": {"password": "pass", "attempts": 1}}
    assert authenticate_user("user", "wrong", db) == "Invalid password"
    assert db["user"]["attempts"] == 2


def test_success_resets_attempts():
    """Успішна автентифікація скидає лічильник"""
    db = {"user": {"password": "pass", "attempts": 2}}
    assert authenticate_user("user", "pass", db) == "Authenticated"
    assert db["user"]["attempts"] == 0
