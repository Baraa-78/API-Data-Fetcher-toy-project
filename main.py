import os
import sqlite3
import numpy as np
from dotenv import load_dotenv
from func_file import Q


def create_table(cursor: sqlite3.Cursor, query=None):
    default = """
    create table products(
        id integer primary key,
        name text,
        price real
    )
    """

    if not query:
        query = default

    try:
        cursor.execute(query)
    except Exception as e:
        print(f"Error: {e}")


def insert_row(cursor: sqlite3.Cursor):

    name = "machine"
    price = np.random.randint(100, 10_000) / 100

    query = """
    insert into products (name, price) values(?, ?)
    """

    try:
        cursor.execute(query, (name, price))

    except Exception as e:
        print(f"Error: {e}")


def show_table(cursor: sqlite3.Cursor):
    query = """select * from products"""

    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        print(*rows, sep="\n")

    except Exception as e:
        print(f"Error: {e}")


def delete_table(cursor: sqlite3.Cursor):
    query = """drop table products"""

    try:
        cursor.execute(query)
        print("products table's been deleted successfully")

    except Exception as e:
        print(f"Error: {e}")


def main():
    load_dotenv()

    conn = sqlite3.connect("Database/mydb.db")
    cursor = conn.cursor()
    insert_row(cursor)
    conn.commit()

    conn.close()


if __name__ == "__main__":
    main()
