import os
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("TAVILY_API_KEY")

print("Key exists:", bool(key))
print("Key prefix:", key[:5] if key else None)