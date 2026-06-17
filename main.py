from func_file import Q
import os, sqlite3
from dotenv import load_dotenv


def main():
    load_dotenv()

    # connect SQL
    conn = sqlite3.connect("Database/mydb.db")
    cursor = conn.cursor()

    len(dir(cursor))
    help(conn.commit)


if __name__ == "__main__":
    main()
