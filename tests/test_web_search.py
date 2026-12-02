from tools.web_search import web_search

query=" Lastest development in Generative AI"

result= web_search(
    query=query,
    max_results=5,
    topic='general',
    time_range="week"
)

print("\n--- SEARCH RESULTS ---")

print("Query:", result["query"])

for index, item in enumerate(result["results"], start=1):
    print(f"\nResult {index}")
    print("Title:", item["title"])
    print("URL:", item["url"])
    print("Content:", item["content"])
    print("Score:", item["score"])
