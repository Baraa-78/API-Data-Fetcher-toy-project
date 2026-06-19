import os
import sys
from pathlib import Path

# Absolute path instead of relative
root_pth = str(Path(__file__).parent.parent)
if root_pth not in sys.path:
    sys.path.append(root_pth)

import json
import subprocess
import time
import requests


RETRY = 5
timeout = 30


# using requests
def requests_get(url, RETRY, timeout):
    for i in range(1, RETRY + 1):
        try:
            response = requests.get(url, timeout=timeout)
            return response

        except Exception:
            if i == RETRY:
                return None
            idle_time = min(2**i, 30)
            print(f"Attempt {i} failed, Retry after {idle_time} seconds")
            time.sleep(idle_time)


# Using curl 8.20.0
def get_using_curl(url, RETRY):

    for i in range(1, RETRY + 6):  # additional 5 trys
        try:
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
            response = json.loads(result.stdout)
            return response
        except Exception:
            if i == RETRY:
                return None
            idle_time = min(2**i, 30)
            print(f"Attempt {i} failed, Retry after {idle_time} seconds")
            time.sleep(idle_time)


def fetch_data(url, RETRY, timeout):

    res = requests_get(url, RETRY, timeout)
    if res is not None:
        print("Succeeded using requests")
        return res
    else:
        print("Try using Curl\n")
        res = get_using_curl(url, RETRY)
        if res is not None:
            print("Succeeded using curl")
            return res
        else:
            print("Failed fetching data")


url = "https://jsonplaceholder.typicode.com/posts"
url = "https://pokeapi.co/api/v2/pokemon?limit=50"

response = fetch_data(url, RETRY, timeout)


# curl_path =os.path.join(root_pth, "curl-8.20.0_5-win64-mingw/bin/curl.exe")
# result = subprocess.run(
#     [
#         curl_path,
#         "-s",
#         url,
#     ],
#     capture_output=True,
#     text=True,
# )
# result
# j_result = json.loads(result.stdout)

# type(response)
