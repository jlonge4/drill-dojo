"""Solutions for 08_classes.py (one good way, not the only way)."""
class BankAccount:
    """deposit adds money. withdraw removes it, but raises ValueError if there
    isn't enough (and leaves the balance alone)."""

    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


class Vector:
    """A 2D vector where Vector(1, 2) + Vector(3, 4) == Vector(4, 6)."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


class Playlist:
    """An ordered list of song names that works with len() and `in`."""

    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)
        return self

    def __len__(self):
        return len(self.songs)

    def __contains__(self, song):
        return song in self.songs
