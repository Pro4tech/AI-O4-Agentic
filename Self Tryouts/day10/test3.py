# Simulate the Loop (Calling a node multiple times) in the graph

from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    count: int
    target:int

def increment_target(state:State):
    state["count"]+=1
    print(f"Incremented target to {state['count']}")
    return state

def router(state:State):
    if state["count"] < state["target"]:
        return "increment"
    else:
        return "end"
    
    
graph=StateGraph(State)

# Add Nodes

graph.add_node("increment_target", increment_target)

# Add edges
graph.add_edge(START, "increment_target")
graph.add_conditional_edges("increment_target", router, {"increment": "increment_target", "end": END})

app=graph.compile()

image=app.get_graph().draw_mermaid_png()
with open("test3.png", "wb") as f:
    f.write(image)

print("Loop 1")
print(app.invoke({"count": 0, "target": 3}))
print("Loop 2")
print(app.invoke({"count": -3, "target": 5}))