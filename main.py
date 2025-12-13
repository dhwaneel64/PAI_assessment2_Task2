from dblayer import connect_db, create_transactions_table
import ui

def main():
    db_path = "supermarket.db"

    conn = connect_db(db_path)
    if conn is None:
        print("could not connect to database")
        return

    create_transactions_table(conn)

    try:
        ui.start(conn)
    finally:
        conn.close()

if __name__ == "__main__":
    main()
