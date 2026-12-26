# Day 10: Advanced LangGraph Orchestration, Loops & Stateful Chat

## Overview
Dives into advanced LangGraph patterns: cyclic loop execution, state accumulation via reducers (`Annotated[list, operator.add]`), LLM graph integration, persistent multi-turn chat with `InMemorySaver`, and a complete ReAct tool-calling agent implemented as a graph.

## File Structure
- `test1.py`: Basic two-node sequential pipeline with diagram generation (`test1.png`).
- `test2.py`: Conditional router graph (`even` vs `odd`) with diagram generation (`test2.png`).
- `test3.py`: Cyclic loop graph executing conditional feedback until a counter reaches target (`test3.png`).
- `test4.py`: State accumulation demonstrating message list append reducer with `Annotated[list, add]` (`test4.png`).
- `program1.py`: Sequential message mutation graph.
- `program2.py`: Conditional branching router graph.
- `program3.py`: Cyclic loop with state termination condition.
- `program4.py`: List state management with size guardrail limit.
- `program5.py`: Single-node LLM graph using Ollama `qwen2.5:7b`.
- `program6.py`: Multi-turn stateful LLM graph with `InMemorySaver` and `thread_id`.
- `program7.py`: Interactive terminal chat application backed by `InMemorySaver`.
- `program8.py`: Complete graph-based ReAct agent with tool binding, tool-calling execution node, and feedback loop.

## Key Patterns & Usage
### 1. State Reducers (`Annotated[list, add]`)
```python
from typing import TypedDict, Annotated
from operator import add

class State(TypedDict):
    # Appends new items rather than overwriting state
    messages: Annotated[list, add]
```

### 2. Graph ReAct Tool-Calling Loop
```python
def route(state: State):
    last_message = state['messages'][-1]
    return "tools" if hasattr(last_message, 'tool_calls') and last_message.tool_calls else "done"

graph = StateGraph(State)
graph.add_node("answer", answer)
graph.add_node("execute_tools", execute_tools)

graph.add_edge(START, "answer")
graph.add_conditional_edges("answer", route, {"tools": "execute_tools", "done": END})
graph.add_edge("execute_tools", "answer")  # Loop back to LLM to summarize
app = graph.compile(checkpointer=InMemorySaver())
```

## Running
```bash
# Cyclic loop test
python day10/test3.py

# State accumulation test
python day10/test4.py

# Interactive terminal chat
python day10/program7.py

# Full graph-based agent with tools
python day10/program8.py
```

