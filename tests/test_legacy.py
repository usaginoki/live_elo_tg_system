import pytest
from live_elo.database import Database
import os

@pytest.fixture
def db():
    # Use in-memory database
    database = Database(":memory:")
    return database

def test_legacy_rating_match(db):
    # "Zhangir Ishmukhamedov": 1638
    db.register_user(1, "Zhangir", "Ishmukhamedov", "Student")
    user = db.get_user(1)
    assert user is not None
    assert user[4] == 1638

def test_legacy_rating_match_case_insensitive(db):
    # "Anuar Nurzhanov": 1594
    db.register_user(2, "anuar", "NURZHANOV", "Staff")
    user = db.get_user(2)
    assert user is not None
    assert user[4] == 1594

def test_no_match_default_elo(db):
    db.register_user(3, "New", "Player", "Student")
    user = db.get_user(3)
    assert user is not None
    assert user[4] == 1500
