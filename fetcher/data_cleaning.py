import data_fetcher as fd
import json


users_url = "https://jsonplaceholder.typicode.com/users"
posts_url = "https://jsonplaceholder.typicode.com/posts"
pokemon_url = "https://pokeapi.co/api/v2/pokemon?limit=50"
book_url = "http://openlibrary.org/search.json?author=tolkien"

response = fd.fetch_data(book_url, json_format=True)
type(response)

with open("book.json", "w") as f:
    json.dump(response, f)
