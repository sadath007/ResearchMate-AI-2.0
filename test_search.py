from researchmate.web_search import search_web

query = "Latest developments in Generative AI"
results = search_web(query, max_results=5)

if results:
    print("\nRESEARCHMATE WEB SEARCH RESULTS\n")
    for index, result in enumerate(results, start=1):
        print(f"\n{index}. {result['title']}")
        print(f"URL: {result['url']}")
        print(f"Summary: {result['snippet']}")
else:
    print("No search results found.")
