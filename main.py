import Database.sql_functions as sq


def main():

    conn, cursor = sq.create_connection("Database/mydb.db")

    print("select option by its number")

    while True:
        select = input(
            "\n1- show Book table\n2- search by book title\n3- search by Author name\n4- End the program\n"
        )

        if select == "1":
            sq.show_books(cursor)
            print("\n\n\n")

        elif select == "2":
            word = input("Enter the name of the book\n")
            print()
            sq.search_book(cursor, word)
            print("\n\n\n")

        elif select == "3":
            word = input("Enter the name of the author\n")
            print()
            sq.search_author(cursor, word)
            print("\n\n\n")

        elif select == "4":
            conn.close()
            print("program has been terminated")
            break

        else:
            print("Invalid input, select only from 1 to 4")


if __name__ == "__main__":
    main()
