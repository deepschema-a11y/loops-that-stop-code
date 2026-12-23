"""same_rows.py - two queries must return the same rows on a test database."""
import sqlite3
from collections import Counter

def same(conn, old, new):
    return Counter(conn.execute(old).fetchall()) == Counter(conn.execute(new).fetchall())

if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("create table b(id integer, seats integer)")
    db.executemany("insert into b values (?, ?)", [(1, 2), (2, 0), (3, None)])
    print(same(db, "select id from b where seats > 0",
                   "select id from b where seats <> 0"))
    print(same(db, "select id from b where seats != 0 or seats is null",
                   "select id from b"))
