import sqlite3

#connect to sqlite db
def connect_db(path):
    try:
        conn = sqlite3.connect(path)
        return conn
    except Exception:
        return None


#create transactions table
def create_transactions_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            basket_id INTEGER,
            item TEXT
        )
    """)
    conn.commit()


#insert one basket of items
def insert_basket(conn, items):
    cursor = conn.cursor()

    #get next basket id
    cursor.execute("SELECT COALESCE(MAX(basket_id), 0) + 1 FROM transactions")
    next_id = cursor.fetchone()[0]

    #insert each item for this basket
    for item in items:
        cursor.execute(
            "INSERT INTO transactions (basket_id, item) VALUES (?, ?)",
            (next_id, item)
        )

    conn.commit()


#load all baskets grouped by basket_id
def load_transactions(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT basket_id, item FROM transactions ORDER BY basket_id")

    rows = cursor.fetchall()

    baskets = {}
    for basket_id, item in rows:
        if basket_id not in baskets:
            baskets[basket_id] = []
        baskets[basket_id].append(item)

    #convert dict to list of baskets
    return list(baskets.values())
