# State Management between Nodes

from typing import TypedDict,Annotated
from operator import add
from langgraph.graph import StateGraph,START,END

class State(TypedDict):
    # Message is a list here
    # Due to the Annotated type, the list will be merged between nodes using the add operator
    # added to the list of messages from the previous node instea of replacing them
    messages: Annotated[list,add]

def first_node(state:State):
    return {"messages": ["first node message"]}

def second_node(state:State):
    return {"messages": ["second node message"]}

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
with open("test4.png", "wb") as f:
    f.write(image)

print(app.invoke({"messages": ["Initial msg"]}))