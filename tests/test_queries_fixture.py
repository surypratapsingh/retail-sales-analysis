"""Runs sql/queries.sql against a tiny in-memory database, so these checks always run (no data/retail.db needed).

Standard library only:  python -m unittest discover -s tests
"""
import sqlite3
import unittest
from pathlib import Path

SQL = (Path(__file__).resolve().parent.parent / "sql" / "queries.sql").read_text(encoding="utf-8")
QUERIES = {int(b.split(".")[0]): b.split("\n", 1)[1] for b in SQL.split("-- Q")[1:]}

SCHEMA = """
CREATE TABLE customers (customer_id INTEGER PRIMARY KEY, country TEXT NOT NULL);
CREATE TABLE products (stock_code TEXT PRIMARY KEY, description TEXT NOT NULL);
CREATE TABLE orders (invoice_no TEXT PRIMARY KEY, customer_id INTEGER NOT NULL, invoice_date TEXT NOT NULL);
CREATE TABLE order_items (invoice_no TEXT NOT NULL, stock_code TEXT NOT NULL, quantity INTEGER NOT NULL, unit_price REAL NOT NULL);
"""


def make_db(n=12):
    """n customers, one per country C01..Cn; customer i buys product Pi once, spending i * 10."""
    con = sqlite3.connect(":memory:")
    con.executescript(SCHEMA)
    for i in range(1, n + 1):
        con.execute("INSERT INTO customers VALUES (?, ?)", (i, f"C{i:02d}"))
        con.execute("INSERT INTO products VALUES (?, ?)", (f"P{i:02d}", f"Product {i}"))
        con.execute("INSERT INTO orders VALUES (?, ?, ?)", (f"INV{i}", i, f"2011-0{1 + i % 9}-15 10:00:00"))
        con.execute("INSERT INTO order_items VALUES (?, ?, 1, ?)", (f"INV{i}", f"P{i:02d}", i * 10.0))
    return con


class TinyDatabase(unittest.TestCase):
    def setUp(self):
        self.con = make_db()

    def tearDown(self):
        self.con.close()

    def run_q(self, n):
        return self.con.execute(QUERIES[n]).fetchall()

    def test_there_are_ten_queries(self):
        self.assertEqual(sorted(QUERIES), list(range(1, 11)))

    def test_q1_totals(self):
        revenue, orders, customers, aov = self.run_q(1)[0]
        self.assertEqual((revenue, orders, customers, aov), (780.0, 12, 12, 65.0))

    def test_q3_top_countries_stops_at_ten_and_sorts_by_revenue(self):
        rows = self.run_q(3)
        self.assertEqual(len(rows), 10)
        self.assertEqual([r[0] for r in rows[:2]], ["C12", "C11"])
        self.assertEqual([r[2] for r in rows], sorted((r[2] for r in rows), reverse=True))

    def test_q5_top_products_stops_at_ten(self):
        rows = self.run_q(5)
        self.assertEqual(len(rows), 10)
        self.assertEqual(rows[0][0], "P12")

    def test_q8_second_highest_customer(self):
        self.assertEqual(self.run_q(8), [(11, "C11", 110.0)])

    def test_q9_buckets_cover_every_customer(self):
        rows = self.run_q(9)
        self.assertEqual(rows, [("1 order", 12, 100.0)])


if __name__ == "__main__":
    unittest.main()
