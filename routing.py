
import os
from typing import TypedDict
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

load_dotenv()

# Initialize Groq models
small_model = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

medium_model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0
)

large_model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# Define state
class State(TypedDict):
    question: str
    complexity: str
    answer: str


# Routing function
def router(state: State):

    question = state["question"].lower()

    if any(word in question for word in
           ["hello", "meaning", "define", "simple"]):
        return "small"

    elif any(word in question for word in
             ["code", "debug", "explain", "analyze"]):
        return "medium"

    else:
        return "large"


# Small model node
def small_node(state: State):

    response = small_model.invoke(state["question"])

    return {
        "complexity": "small",
        "answer": response.content
    }


# Medium model node
def medium_node(state: State):

    response = medium_model.invoke(state["question"])

    return {
        "complexity": "medium",
        "answer": response.content
    }


# Large model node
def large_node(state: State):

    response = large_model.invoke(state["question"])

    return {
        "complexity": "large",
        "answer": response.content
    }


# Build LangGraph
graph = StateGraph(State)

graph.add_node("small", small_node)
graph.add_node("medium", medium_node)
graph.add_node("large", large_node)

graph.add_conditional_edges(
    START,
    router,
    {
        "small": "small",
        "medium": "medium",
        "large": "large"
    }
)

graph.add_edge("small", END)
graph.add_edge("medium", END)
graph.add_edge("large", END)

# Compile
app = graph.compile()


# Execute
while True:

    question = input("\nEnter your question (exit to quit): ")

    if question.lower() == "exit":
        break

    result = app.invoke({
        "question": question,
        "complexity": "",
        "answer": ""
    })

    print("\nSelected Model:", result["complexity"])
    print("\nAnswer:", result["answer"])
