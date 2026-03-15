from typing import TypedDict, List
from langgraph.graph import StateGraph, END

from agent import get_llm, INSTRUCTIONS
from tools import get_top_stories

llm = get_llm()


class AgentState(TypedDict):
    user_input: str
    stories: list
    analysis: str
    response: str


# Node 1: Fetch Stories
def fetch_stories(state: AgentState):

    stories = get_top_stories.invoke({"limit": 10})

    return {"stories": stories}


# Node 2: Analyze Trends
def analyze_trends(state: AgentState):

    stories = state["stories"]

    prompt = f"""
{INSTRUCTIONS}

Here are top HackerNews stories:

{stories}

Identify major tech trends and discussions.
"""

    result = llm.invoke(prompt)

    return {"analysis": result.content}


# Node 3: Generate Response
def generate_response(state: AgentState):

    prompt = f"""
User asked:
{state['user_input']}

HN analysis:
{state['analysis']}

Answer the user question clearly.
"""

    result = llm.invoke(prompt)

    return {"response": result.content}


# Build Graph
builder = StateGraph(AgentState)

builder.add_node("fetch_stories", fetch_stories)
builder.add_node("analyze_trends", analyze_trends)
builder.add_node("generate_response", generate_response)

builder.set_entry_point("fetch_stories")

builder.add_edge("fetch_stories", "analyze_trends")
builder.add_edge("analyze_trends", "generate_response")
builder.add_edge("generate_response", END)

graph = builder.compile()