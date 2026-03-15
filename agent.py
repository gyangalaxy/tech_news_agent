# from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from config import MODEL, BASE_URL, NEBIUS_API_KEY
import os 

import os
from dotenv import load_dotenv

INSTRUCTIONS = """
You are a HackerNews tech analyst.

Analyze stories and identify:

- tech trends
- controversial discussions
- insightful comments
- startup and AI developments

Provide engaging insights like a tech journalist.
"""

def get_llm():

    # return ChatOpenAI(
    #     model=MODEL,
    #     api_key=NEBIUS_API_KEY,
    #     base_url=BASE_URL,
    #     temperature=0.7,
    # )

    return ChatGroq(
        # model_name="llama-3.3-70b-versatile",
        model_name="llama-3.1-8b-instant",
        temperature=0,           # 0 = deterministic — more reliable for structured output
        groq_api_key=os.getenv("GROQ_API_KEY")
        )