from tools.web_reader import web_reader

url = "https://www.python.org/"

content = web_reader(url)

print("\n--- WEBPAGE CONTENT ---")
print(content[:2000])