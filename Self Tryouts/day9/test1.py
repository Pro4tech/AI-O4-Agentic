from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class State(TypedDict):
    message: str

# Define the Graph Nodes
def greet(state:State) -> State:
    return {
        "message": f" Hi {state["message"]}",
    }


# Create the Graph
graph = StateGraph(State)

graph.add_node("greet",greet)

graph.add_edge(START,"greet")

graph.add_edge("greet",END)

# Compile the graph
app=graph.compile()

# Generate the Mermaid diagram and save it as a PNG file
image = app.get_graph().draw_mermaid_png()
with open("graph-1.png", "wb") as f:
    f.write(image)

# Trigger the graph with an initial state
print(app.invoke({"message": "Pritesh"}))  # Initial state with an empty message