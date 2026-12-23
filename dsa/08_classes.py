"""
08 - CLASSES

    class Dog:
        def __init__(self, name):      runs on Dog("Rex")
            self.name = name

        def speak(self):
            return f"{self.name} says woof"

        def __repr__(self):            what print(dog) shows
            return f"Dog({self.name!r})"

Dunder methods hook into Python syntax:

    __len__  -> len(x)       __eq__       -> x == y
    __add__  -> x + y        __contains__ -> item in x
"""
from checker import check, summary, t


class BankAccount:
    """deposit adds money. withdraw removes it, but raises ValueError if there
    isn't enough (and leaves the balance alone)."""

    def __init__(self, balance=0):
        """Store the starting balance as self.balance."""
        # YOUR CODE HERE
        pass

    def deposit(self, amount):
        """Add amount to the balance."""
        # YOUR CODE HERE
        pass

    def withdraw(self, amount):
        """Remove amount, or raise ValueError("insufficient funds")."""
        # YOUR CODE HERE
        pass


class Vector:
    """A 2D vector where Vector(1, 2) + Vector(3, 4) == Vector(4, 6)."""

    def __init__(self, x, y):
        """Store x and y."""
        # YOUR CODE HERE
        pass

    def __add__(self, other):
        """Return a NEW Vector."""
        # YOUR CODE HERE
        pass

    def __eq__(self, other):
        """True if both x and y match."""
        # YOUR CODE HERE
        pass

    def __repr__(self):
        """Return a string like "Vector(1, 2)"."""
        # YOUR CODE HERE
        pass


class Playlist:
    """An ordered list of song names that works with len() and `in`."""

    def __init__(self):
        """Start with no songs."""
        # YOUR CODE HERE
        pass

    def add(self, song):
        """Add a song to the end. Return self so calls can be chained:
        playlist.add("a").add("b")"""
        # YOUR CODE HERE
        pass

    def __len__(self):
        """Number of songs."""
        # YOUR CODE HERE
        pass

    def __contains__(self, song):
        """True if the song is in the playlist."""
        # YOUR CODE HERE
        pass


if __name__ == "__main__":
    def bank_account():
        account = BankAccount(10)
        account.deposit(5)
        account.withdraw(3)
        return account.balance

    def bank_account_overdraw():
        account = BankAccount(10)
        try:
            account.withdraw(99)
        except ValueError:
            return "ValueError", account.balance
        return "no error raised", account.balance

    def vector():
        a, b = Vector(1, 2), Vector(3, 4)
        return a + b == Vector(4, 6), a == b, repr(a)

    def playlist():
        p = Playlist().add("a").add("b")
        return len(p), "a" in p, "z" in p, len(Playlist())

    bank = [BankAccount.__init__, BankAccount.deposit, BankAccount.withdraw]
    check(bank_account, t(out=12), uses=bank)
    check(bank_account_overdraw, t(out=("ValueError", 10)), uses=bank)
    check(vector, t(out=(True, False, "Vector(1, 2)")),
          uses=[Vector.__init__, Vector.__add__, Vector.__eq__, Vector.__repr__])
    check(playlist, t(out=(2, True, False, 0)),
          uses=[Playlist.__init__, Playlist.add, Playlist.__len__, Playlist.__contains__])
    summary()
