from dotenv import load_dotenv
import os
import requests

# Step 1: Load environment variables from .env file
load_dotenv()

# Step 2: Get API key securely
API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise ValueError("API_KEY not found. Please set it in the .env file")

# Step 3: Prepare secure headers
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Step 4: Make secure API request
url = "https://jsonplaceholder.typicode.com/posts/2"


response = requests.get(url, headers=headers, timeout=10)

# Step 5: Handle response
if response.status_code == 200:
    print("Secure API Response:")
    print(response.json())
else:
    print("Error occurred")
    print("Status Code:", response.status_code)