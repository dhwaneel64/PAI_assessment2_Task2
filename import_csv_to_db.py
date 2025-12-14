import sqlite3
import csv

#connect to database
db_path = "supermarket.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

#create table if not exists
cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        basket_id TEXT,
        item TEXT
    )
""")

#dictionary to collect baskets
baskets = {}

#read csv file
with open("Supermarket_dataset_PAI.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)  #uses header row

    for row in reader:
        member = row["Member_number"].strip()
        date = row["Date"].strip()
        item = row["itemDescription"].strip()

        #basket id formed by member and date
        basket_key = f"{member}_{date}"

        #add item to basket list
        if basket_key not in baskets:
            baskets[basket_key] = []
        baskets[basket_key].append(item)

#insert baskets into sqlite
for basket_id, items in baskets.items():
    for item in items:
        cursor.execute(
            "INSERT INTO transactions (basket_id, item) VALUES (?, ?)",
            (basket_id, item)
        )

conn.commit()
conn.close()

print("import completed successfully")
print(f"total baskets inserted: {len(baskets)}")
