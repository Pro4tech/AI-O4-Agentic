from typing import TypedDict
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    number: int
    result:str

def get_number(state:State):
    return state

def handled_even(state:State):
    state["result"]=f"{state['number']} is even"
    return state


def handled_odd(state:State):
    state["result"]=f"{state['number']} is odd"
    return state

def router(state:State):
    if state["number"]%2==0:
        return "even"
    else:
        return "odd"
    
graph=StateGraph(State)

# Add Nodes

graph.add_node("get-number", get_number)
graph.add_node("handled-even", handled_even)
graph.add_node("handled-odd", handled_odd)

# Add edges
graph.add_edge(START, "get-number")
graph.add_conditional_edges("get-number", router, {"even": "handled-even", "odd": "handled-odd"})
graph.add_edge("handled-even", END)
graph.add_edge("handled-odd", END)

app=graph.compile()

image=app.get_graph().draw_mermaid_png()
with open("test2.png", "wb") as f:
    f.write(image)

print(app.invoke({"number": 8}))
print(app.invoke({"number": 5}))