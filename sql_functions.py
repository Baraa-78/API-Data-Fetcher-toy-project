import sqlite3
import numpy as np


def create_connection(path) -> tuple[sqlite3.Connection, sqlite3.Cursor]:
    conn = sqlite3.connect(path)
    return (conn, conn.cursor())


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


def delete_row(cursor: sqlite3.Cursor, id):
    query = """
    delete from products
    where id = ?
    """
    try:
        cursor.execute(query, (id,))
    except Exception as e:
        print(f"Error: {e}")


def update_value(cursor: sqlite3.Cursor):
    query = """
    update products
    set price = 111
    where id = 1
    """
    try:
        cursor.execute(query)
    except Exception as e:
        print(f"Error: {e}")
