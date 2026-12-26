# Day 5: Agent Memory & Session Persistence

## Overview
Adds stateful memory to agents. Contrasts stateless execution with short-term in-memory checkpoints (`InMemorySaver`) and long-term disk persistence (`SqliteSaver`), enabling multi-turn conversation context isolated by `thread_id`.

## File Structure
- `short-term.py`: Quick prototype of `InMemorySaver` with `thread_id` config.
- `sqlite-memory.py`: Initial SQLite session table setup prototype.
- `day5/code/program1.py`: Stateless agent baseline (forgets previous messages).
- `day5/code/program2.py`: Single-session in-memory agent with `InMemorySaver`.
- `day5/code/program3.py`: Multi-session in-memory CLI agent with `/sessions`, `/new`, `/switch` commands.
- `day5/code/program4.py`: Multi-session persistent agent using `SqliteSaver` storing conversations in `memory.db`.
- `day5/notes/introduction.pdf`: Module notes on conversational memory and checkpoints.

## Key Patterns & Usage
### 1. In-Memory State (`InMemorySaver`)
```python
from langgraph.checkpoint.memory import InMemorySaver

agent = create_agent(model=model, checkpointer=InMemorySaver())
config = {"configurable": {"thread_id": "session_1"}}
response = agent.invoke({"messages": [HumanMessage(content="My name is Amit.")]}, config=config)
```

### 2. Persistent SQLite State (`SqliteSaver`)
```python
from langgraph.checkpoint.sqlite import SqliteSaver

with SqliteSaver.from_conn_string("memory.db") as checkpointer:
    agent = create_agent(model=model, checkpointer=checkpointer)
    config = {"configurable": {"thread_id": "session_1"}}
    response = agent.invoke({"messages": [HumanMessage(content="What is my name?")]}, config=config)
```

## Running
```bash
# In-memory test
python day5/short-term.py

# Multi-session SQLite persistent agent
cd day5/day5/code && python program4.py
```

