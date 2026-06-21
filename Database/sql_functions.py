import sqlite3
import numpy as np


def create_connection(path) -> tuple[sqlite3.Connection, sqlite3.Cursor]:
    conn = sqlite3.connect(path)
    return (conn, conn.cursor())


def show_table(cursor: sqlite3.Cursor, table):
    query = f"""select * from {table}"""

    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        print(*rows, sep="\n")

    except Exception as e:
        print(f"Error: {e}")


def show_books(cursor: sqlite3.Cursor):
    query = """select title from book"""

    try:
        cursor.execute(query)
        rows = cursor.fetchall()

        for row in rows:
            print(row[0])

    except Exception as e:
        print(f"Error: {e}")


def delete_table(cursor: sqlite3.Cursor, table):
    query = f"""drop table {table}"""

    try:
        cursor.execute(query)
        print(f"{table} table's been deleted successfully")

    except Exception as e:
        print(f"Error: {e}")


def search_book(cursor: sqlite3.Cursor, title):
    query = """
    
    select B.title, A.name as Author_name, B.first_publish_year
    from Book B 
    join BookAuthor BA on B.key = BA.book_key
    join Author A on A.key = BA.author_key
    where UPPER(B.title) like UPPER(?)
    """
    try:
        cursor.execute(query, (f"%{title}%",))
        rows = cursor.fetchall()
        if rows:
            print(*rows, sep="\n")
        else:
            print("Not found")
    except Exception as e:
        print(f"Error: {e}")


def search_author(cursor: sqlite3.Cursor, author):
    query = """
    
    select B.title, A.name  from Book B 
    join BookAuthor BA on B.key = BA.book_key
    join Author A on A.key = BA.author_key
    where UPPER(A.name) like UPPER(?)
    """

    try:
        cursor.execute(query, (f"%{author}%",))
        rows = cursor.fetchall()
        if rows:
            print(*rows, sep="\n")
        else:
            print("Not found")
    except Exception as e:
        print(f"Error: {e}")


# def insert_row(cursor: sqlite3.Cursor):

#     name = "machine"
#     price = np.random.randint(100, 10_000) / 100

#     query = """
#     insert into products (name, price) values(?, ?)
#     """

#     try:
#         cursor.execute(query, (name, price))

#     except Exception as e:
#         print(f"Error: {e}")


# def delete_row(cursor: sqlite3.Cursor, id):
#     query = """
#     delete from products
#     where id = ?
#     """
#     try:
#         cursor.execute(query, (id,))
#     except Exception as e:
#         print(f"Error: {e}")


# def update_value(cursor: sqlite3.Cursor):
#     query = """
#     update products
#     set price = 111
#     where id = 1
#     """
#     try:
#         cursor.execute(query)
#     except Exception as e:
#         print(f"Error: {e}")
