# Day 9: Deterministic Workflows & Graph Orchestration (LangGraph)

## Overview
Introduces deterministic workflow orchestration using LangGraph. Explores defining schemas with Python's `TypedDict`, constructing sequential pipelines, implementing conditional branching with router functions, and compiling Mermaid diagrams to PNG.

## File Structure
- `test1.py`: Single-node greeting graph (`START -> greet -> END`) compiled to `graph-1.png`.
- `test2.py`: Multi-node sequential data transformation pipeline (`count_words -> summarize`) compiled to `graph-2.png`.
- `test3.py`: Conditional branching router pipeline (`get_number -> router -> even_node / odd_node -> END`) compiled to `graph-3.png`.
- `graph-1.png`, `graph-2.png`, `graph-3.png`: Rendered Mermaid workflow diagrams.

## Key Patterns & Usage
### 1. Sequential Pipeline
```python
from langgraph.graph import StateGraph, START, END

graph = StateGraph(State)
graph.add_node("count_words", count_words)
graph.add_node("summarize", summarize)

graph.add_edge(START, "count_words")
graph.add_edge("count_words", "summarize")
graph.add_edge("summarize", END)
app = graph.compile()
```

### 2. Conditional Routing & Visualization
```python
def router(state: State):
    return "even" if state["number"] % 2 == 0 else "odd"

graph.add_conditional_edges("get_number", router, {"even": "even_node", "odd": "odd_node"})
app = graph.compile()

# Generate Mermaid PNG
image = app.get_graph().draw_mermaid_png()
with open("graph-3.png", "wb") as f:
    f.write(image)
```

## Running
```bash
python day9/test1.py
python day9/test2.py
python day9/test3.py
```

