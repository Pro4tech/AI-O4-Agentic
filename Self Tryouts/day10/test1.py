from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    message: str

def first_node(state:State):
    return {"message": "Hello, World! from 1st Node"}

def second_node(state:State):
    return {"message": "Hello, World! from 2nd Node"}

graph=StateGraph(State)

# Add Nodes

graph.add_node("first_node", first_node)
graph.add_node("second_node", second_node)

# Add edges
graph.add_edge(START, "first_node")
graph.add_edge("first_node", "second_node")
graph.add_edge("second_node", END)

app=graph.compile()

image=app.get_graph().draw_mermaid_png()
with open("test1.png", "wb") as f:
    f.write(image)

print(app.invoke({"message": "Initial msg"}))