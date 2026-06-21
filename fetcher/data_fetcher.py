import json
import os
import subprocess
import sys
import time
from pathlib import Path

import requests

# Absolute path instead of relative
root_pth = str(Path(__file__).parent.parent)
if root_pth not in sys.path:
    sys.path.append(root_pth)


RETRY = 5
timeout = 30


# using requests
def requests_get(url, RETRY=RETRY, timeout=timeout):
    for i in range(1, RETRY + 1):
        try:
            response = requests.get(url, timeout=timeout)
            return response

        except Exception:
            if i == RETRY:
                print("last attempt has failed\n")
                return None
            idle_time = min(2**i, 30)
            print(f"Attempt {i} failed, Retry after {idle_time} seconds")
            time.sleep(idle_time)


# Using curl 8.20.0
# Manually installed
def curl_get(url):

    class CURLError(Exception):
        def __init__(self, code):
            super().__init__(f"Couldn't fetch data, returncode={code}")

        pass

    curl_path = os.path.join(root_pth, "curl-8.20.0_5-win64-mingw/bin/curl.exe")
    result = subprocess.run(
        [
            curl_path,
            "-s",
            url,
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:  # If failed
        raise CURLError(result.returncode)
    return result


def get_using_curl(url, RETRY=RETRY):

    RETRY += 5  # additional 5 trys
    for i in range(1, RETRY + 1):
        try:
            return curl_get(url)

        except Exception as e:
            if i == RETRY:
                print("last attempt has failed\n")
                return None
            idle_time = min(2**i, 30)
            print(
                f"Attempt {i} failed", e, f"Retry after {idle_time} seconds", sep="\n"
            )
            time.sleep(idle_time)


def fetch_data(url, RETRY=RETRY, timeout=timeout, json_format=False):

    res = requests_get(url, RETRY, timeout)

    if res is not None:
        print("Succeeded using requests")

        if json_format:
            try:
                return res.json()
            except Exception:
                print("Couldn't convert to json, returned the main format")
                return res
        return res

    else:
        print("Try using Curl\n")
        res = get_using_curl(url, RETRY)

        if res is not None:
            print("Succeeded using curl")

            if json_format:
                try:
                    return json.loads(res.stdout)
                except Exception:
                    print("Couldn't convert to json, returned the main format")
                    return res
            return res

        else:
            print("Failed fetching data, try again later")


users = "https://jsonplaceholder.typicode.com/users"
posts = "https://jsonplaceholder.typicode.com/posts"
pokemon = "https://pokeapi.co/api/v2/pokemon?limit=50"
book = "http://openlibrary.org/search.json?author=tolkien"

# response = fetch_data(book, json_format=1)
