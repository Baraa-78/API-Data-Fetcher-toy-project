import os
import numpy as np
from dotenv import load_dotenv
from func_file import Q
import Database.sql_functions as sq
import fetcher.fetch_data


def main():
    load_dotenv()

    conn, cursor = sq.create_connection("Database/mydb.db")
    sq.show_table(cursor)
    conn.commit()

    conn.close()


if __name__ == "__main__":
    main()
