from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class State(TypedDict):
    number: int
    result: str

def get_number(state: State):
    return state

def even_node(state: State):
    return {"result": f"{state['number']} is even"}

def odd_node(state: State):
    return {"result": f"{state['number']} is odd"}


# Router Function
def router(state: State):
    # return state based on calculation
    return "even" if state["number"] % 2 == 0 else "odd"

graph=StateGraph(State)

# Add the nodes
graph.add_node("get_number", get_number)
graph.add_node("even_node", even_node)
graph.add_node("odd_node", odd_node)

graph.add_edge(START, "get_number")
graph.add_conditional_edges("get_number", router,{"even":"even_node","odd":"odd_node"})
graph.add_edge("even_node", END)
graph.add_edge("odd_node", END)

# Compile the graph
app=graph.compile()

# Generate the Mermaid diagram and save it as a PNG file
image = app.get_graph().draw_mermaid_png()
with open("graph-3.png", "wb") as f:
    f.write(image)

# Trigger the graph with an initial state
initial_state = {"number": 10, "summary": ""}
print(app.invoke(initial_state))  # Initial state with an empty message