# import data_fetcher as fd
import json
import os
from pathlib import Path
import data_fetcher as fd

users_url = "https://jsonplaceholder.typicode.com/users"
posts_url = "https://jsonplaceholder.typicode.com/posts"
pokemon_url = "https://pokeapi.co/api/v2/pokemon?limit=50"
book_url = "http://openlibrary.org/search.json?author=tolkien"

# response = fd.fetch_data(book_url, json_format=True)

# with open("book.json", "w") as f:
#     json.dump(response, f)

# After saving all url content in json file

# print(os.listdir())


def get_book():
    book_pth = Path(__file__).parent / "book.json"
    with open(book_pth, "r") as f:
        return json.load(f)
        book = json.load(f)


# book.keys()
# len(book["docs"])  # 100
# len(book["docs"][0].keys())  # 16

# book["docs"][11]["cover_edition_key"]

# ls = []
# for i in range(len(book["docs"])):
#     oj = book["docs"][i]["cover_edition_key"]

#     if type(oj) is str:
#         ls.append(oj)
#     else:
#         for x in oj:
#             ls.append(x)

# set(ls), len(set(ls))
