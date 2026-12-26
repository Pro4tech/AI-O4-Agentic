from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class State(TypedDict):
    text: str
    word_count: int
    summary: str


def count_words(state:State):
    return {"word_count": len(state["text"].split())}

def summarize(state:State):
    summary = f"#words is {state['word_count']}, #characters : {len(state['text'])}"
    return {"summary": summary}

# Create the Graph
graph=StateGraph(State)

# Add the nodes
graph.add_node("count_words", count_words)
graph.add_node("summarize", summarize)

graph.add_edge(START, "count_words")
graph.add_edge("count_words", "summarize")
graph.add_edge("summarize", END)

# Compile the graph
app=graph.compile()

# Generate the Mermaid diagram and save it as a PNG file
image = app.get_graph().draw_mermaid_png()
with open("graph-2.png", "wb") as f:
    f.write(image)

# Trigger the graph with an initial state
initial_state = {"text": "Hi Pritesh.", "word_count": 0, "summary": ""}

print(app.invoke(initial_state))  # Initial state with an empty message