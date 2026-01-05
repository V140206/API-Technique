import os
import requests

api_key = os.getenv("API_KEY")

headers = {
    "Authorization": f"Bearer {api_key}"
}
response = requests.get("https://jsonplaceholder.typicode.com/posts/2", headers=headers)

