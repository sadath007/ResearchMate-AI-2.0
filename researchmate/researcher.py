from researchmate.web_search import search_web
from researchmate.llm import generate_response


def conduct_research(topic):

    search_results = search_web(topic, max_results=5)

    if not search_results:
        return {
            "answer": "I couldn't find web search results. Please try again.",
            "sources": []
        }

    source_context = ""

    for index, result in enumerate(search_results, start=1):
        source_context += f"""
Source {index}
Title: {result['title']}
URL: {result['url']}
Information: {result['snippet']}
"""

    prompt = f"""
You are ResearchMate AI 2.0, an AI research assistant.

Research topic: {topic}

Analyze the following web search results:

{source_context}

Instructions:
1. Explain the topic clearly.
2. Use information from the supplied sources.
3. Add source numbers such as [1] and [2].
4. Do not invent facts, statistics, or citations.
5. Mention uncertainty or missing information.
6. End with a short conclusion.
"""

    answer = generate_response(prompt)

    return {
        "answer": answer,
        "sources": search_results
    }
