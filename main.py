import os
import sqlite3
from dotenv import load_dotenv
from func_file import Q
import numpy as np


def create_table(cursor: sqlite3.Cursor, query=None):
    default = """
    create table products(
        id int primary key,
        name text,
        price real
    )
    """

    if query:
        query = default

    try:
        cursor.execute(query)
    except Exception as e:
        print(f"Eception: {e}")


def insert_row(cursor: sqlite3.Cursor, table_name):
    query = """
    insert into ?(name, price) values()
    """


def main():
    load_dotenv()

    # connect SQL
    conn = sqlite3.connect("Database/mydb.db")
    cursor = conn.cursor()
    create_table(cursor)

    conn.close()


if __name__ == "__main__":
    main()
