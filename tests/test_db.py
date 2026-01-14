import pytest
from live_elo.database import Database
import sqlite3

@pytest.fixture
def db():
    # Use in-memory database
    database = Database(":memory:")
    return database

def test_setup_database(db):
    cursor = db.conn.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [row[0] for row in cursor.fetchall()]
    assert "users" in tables
    assert "games" in tables

def test_register_user(db):
    assert db.register_user(1, "John", "Doe", "Student")
    user = db.get_user(1)
    assert user is not None
    assert user[1] == "John"
    assert user[2] == "Doe"
    assert user[4] == 1500  # Default ELO

def test_register_duplicate_user(db):
    db.register_user(1, "John", "Doe", "Student")
    assert not db.register_user(1, "John", "Doe", "Student")

def test_create_and_confirm_game(db):
    db.register_user(1, "P1", "One", "Student")
    db.register_user(2, "P2", "Two", "Student")
    
    game_id = db.create_game(1, 2, 3, 1)
    assert game_id != -1
    
    # Check game exists and is unconfirmed
    cursor = db.conn.execute("SELECT confirmed FROM games WHERE game_id = ?", (game_id,))
    assert cursor.fetchone()[0] == 0
    
    db.confirm_game(game_id)
    cursor = db.conn.execute("SELECT confirmed FROM games WHERE game_id = ?", (game_id,))
    assert cursor.fetchone()[0] == 1

def test_update_elo(db):
    db.register_user(1, "P1", "One", "Student")
    db.update_elo(1, 1550)
    user = db.get_user(1)
    assert user[4] == 1550
    assert user[5] == 1  # games_played incremented
