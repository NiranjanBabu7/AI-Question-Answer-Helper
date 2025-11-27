# AI Question-Answer Helper

A simple agentic AI system that:
- Uses a dictionary-based search tool for factual questions
- Uses reasoning for conversational queries
- Maintains short-term memory (3 messages)
- Runs on FastAPI

## Run Instructions

1. Install dependencies:
   pip install -r requirements.txt

2. Start server:
   uvicorn main:app --reload

3. Test API:
   POST → http://127.0.0.1:8000/chat
   Body:
   {
      "message": "What is the capital of India?"
   }
