from ddgs import DDGS

def search_web(query, max_results=5):
    try:
        with DDGS() as ddgs:
            search_results = ddgs.text(
                query,
                max_results=max_results
            )

            results = []

            for result in search_results:
                results.append({
                    "title": result.get("title", "Untitled"),
                    "url": result.get("href", ""),
                    "snippet": result.get("body", "")
                })

            return results

    except Exception as error:
        print(f"Web search error: {error}")
        return []
