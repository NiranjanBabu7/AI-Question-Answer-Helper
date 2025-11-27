# agent/tool.py

FACT_DB = {
    "capital of india": "New Delhi",
    "capital india": "New Delhi",
    "what is the capital of india": "New Delhi",

    "capital of france": "Paris",
    "what is the capital of france": "Paris",

    "capital of japan": "Tokyo",
    "what is the capital of japan": "Tokyo",

    "president of india": "Droupadi Murmu (as of 2025)",
    "who is the president of india": "Droupadi Murmu (as of 2025)",

    "speed of light": "299,792,458 m/s"
}

def search_tool(query: str) -> str:
    query = query.lower().strip()

    # direct match first
    if query in FACT_DB:
        return FACT_DB[query]

    # fuzzy contains match
    for key in FACT_DB:
        if key in query:
            return FACT_DB[key]

    return "Sorry, I don't have that information in my factual database."
