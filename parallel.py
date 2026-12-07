import os
from dotenv import load_dotenv
from typing import TypedDict
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, START, END

# Load environment variables
load_dotenv()

# Get Groq API key
api_key = os.getenv("GROQ_API_KEY") or os.getenv("GROQ_API")
if not api_key:
    raise ValueError("GROQ API KEY NOT FOUND")

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
    api_key=api_key
)


# Define Student State
class StudentInfo(TypedDict):
    name: str
    roll_no: str
    course: str
    combined_output: str


# Node 1: Name
def name_node(state: StudentInfo):
    return {
        "name": state["name"]
    }


# Node 2: Roll Number
def roll_no_node(state: StudentInfo):
    return {
        "roll_no": state["roll_no"]
    }


# Node 3: Course
def course_node(state: StudentInfo):
    return {
        "course": state["course"]
    }


# Final Node: Combined Output
def final_node(state: StudentInfo):

    prompt = f"""Create a professional student profile.
    Student Name: {state['name']} 
    Roll Number: {state['roll_no']}
    Course: {state['course']}
    Combine all three details into a clear student profile.
    IMPORTANT:
    - Return plain text only.
    - Do not use Markdown.
    - Do not use asterisks (*).
    - Do not use bold formatting.
    """

    response = llm.invoke(prompt)

    return {
        "combined_output": response.content
    }


# Create State Graph
graph = StateGraph(StudentInfo)


# Add Nodes
graph.add_node("name_node", name_node)
graph.add_node("roll_no_node", roll_no_node)
graph.add_node("course_node", course_node)
graph.add_node("final_node", final_node)


# Parallel Workflow
graph.add_edge(START, "name_node")
graph.add_edge(START, "roll_no_node")
graph.add_edge(START, "course_node")


# Synchronize all parallel nodes
graph.add_edge(
    ["name_node", "roll_no_node", "course_node"],
    "final_node"
)


# End Workflow
graph.add_edge("final_node", END)


# Compile Graph
app = graph.compile()


# Execute Workflow
if __name__ == "__main__":

    student_data = {
        "name": "John Doe",
        "roll_no": "123456",
        "course": "Computer Science",
        "combined_output": ""
    }

    result = app.invoke(student_data)

    print("\n===== STUDENT INFORMATION =====")

    print("Name:", result["name"])
    print("Roll Number:", result["roll_no"])
    print("Course:", result["course"])

    print("\n===== COMBINED OUTPUT =====")

    print(result["combined_output"])
