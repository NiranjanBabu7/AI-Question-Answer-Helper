# agent/agent_logic.py

from agent.tool import search_tool
from agent.memory import ShortMemory

memory = ShortMemory()

def is_factual(question: str) -> bool:
    factual_keywords = ["capital", "who is", "what is", "speed", "define"]
    return any(k in question.lower() for k in factual_keywords)

def agent_response(user_msg: str) -> str:
    memory.add(f"User: {user_msg}")

    # If factual → use tool
    if is_factual(user_msg):
        tool_response = search_tool(user_msg)
        memory.add(f"Agent (tool): {tool_response}")
        return tool_response

    # Non-factual → normal conversational text
    context = memory.get_context()
    return f"I see! Based on our conversation so far: \n{context}\n\nYour latest message sounds conversational. How can I help?"
