import os
import sys
import sqlite3
import unittest

#to import dblayer.py from parent folder task2
current_dir = os.path.dirname(__file__)
parent_dir = os.path.dirname(current_dir)
sys.path.append(parent_dir)

from dblayer import (
    connect_db,
    create_transactions_table,
    insert_basket,
    load_transactions
)

TEST_DB = "test_supermarket.db"


class TestDBLayer(unittest.TestCase):

    def setUp(self):
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)

        self.conn = connect_db(TEST_DB)
        create_transactions_table(self.conn)

    def tearDown(self):
        self.conn.close()
        if os.path.exists(TEST_DB):
            os.remove(TEST_DB)

    def test_table_created(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='transactions'
        """)
        result = cursor.fetchone()
        self.assertIsNotNone(result)

    def test_insert_single_basket(self):
        basket = ["bread", "milk", "eggs"]

        insert_basket(self.conn, basket)

        cursor = self.conn.cursor()
        cursor.execute("SELECT basket_id, item FROM transactions")
        rows = cursor.fetchall()

        self.assertEqual(len(rows), 3)

        basket_ids = {row[0] for row in rows}
        self.assertEqual(len(basket_ids), 1)

        items = sorted([row[1] for row in rows])
        self.assertEqual(items, ["bread", "eggs", "milk"])

    def test_insert_two_baskets(self):
        insert_basket(self.conn, ["bread", "butter"])
        insert_basket(self.conn, ["milk", "eggs"])

        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT basket_id, item FROM transactions ORDER BY basket_id, item"
        )
        rows = cursor.fetchall()

        self.assertEqual(len(rows), 4)

        basket_ids = {row[0] for row in rows}
        self.assertEqual(len(basket_ids), 2)

    def test_load_transactions(self):
        insert_basket(self.conn, ["bread", "milk"])
        insert_basket(self.conn, ["eggs", "butter", "milk"])

        baskets = load_transactions(self.conn)

        self.assertEqual(len(baskets), 2)

        basket_set = [set(b) for b in baskets]
        self.assertIn(set(["bread", "milk"]), basket_set)
        self.assertIn(set(["eggs", "butter", "milk"]), basket_set)


if __name__ == "__main__":
    unittest.main()
