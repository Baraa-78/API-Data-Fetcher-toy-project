import sys
from pathlib import Path

# Absolute path instead of relative
root_pth = str(Path(__file__).parent.parent)
if root_pth not in sys.path:
    sys.path.append(root_pth)

import Database.sql_functions as sq
import requests, time
import subprocess, json

RETRY = 5
timeout = 30

url = "https://jsonplaceholder.typicode.com/posts"
url = "https://pokeapi.co/api/v2/pokemon?limit=50"


# using requests
def requests_get(url, RETRY, timeout):
    for i in range(1, RETRY + 1):
        try:
            response = requests.get(url, timeout=timeout)
            if response.ok:
                return response
        except Exception:
            if i == RETRY:
                return None
            idle_time = 2**i
            print(f"Attempt {i} failed, Retry after {idle_time} seconds")
            time.sleep(idle_time)


def get_using_curl(url):

    result = subprocess.run(
        [
            "curl-8.20.0_5-win64-mingw/bin/curl.exe",
            "-s",
            url,
        ],
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


res = requests_get(url, RETRY, timeout)
if res is not None:
    print("Succeeded using requests")
else:
    
res.json()


response = requests.get("https://pokeapi.co/api/v2/pokemon?limit=50")
