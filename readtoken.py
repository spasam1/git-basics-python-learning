import os 
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Read the variable using the exact name you gave it in .env
github_token = os.getenv("GITHUB_TOKEN")

print("Token loaded successfully:", github_token[:4] + "...")