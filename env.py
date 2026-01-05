from dotenv import load_dotenv
import os
load_dotenv()
API_KEY = os.getenv("API_KEY")
print(f"Your API key is: {API_KEY}")