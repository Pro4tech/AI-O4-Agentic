# Day 11: Plan-and-Execute Agent Pattern with Web Search (Tavily & LangGraph)

## Overview
Implements the **Plan-and-Execute** multi-step agent architecture using LangGraph. Unlike reactive single-step agents, this workflow first breaks down complex user requests into structured research steps (Planner), iterates through each step fetching live web context via Tavily Search (Executor loop), and synthesizes findings into a cohesive report (Finalizer).

## File Structure
- `code/state.py`: `State` (`TypedDict`) tracking `user_request`, `plan`, `current_step`, `execution_result`, and `final_result`.
- `code/prompts.py`: Prompt templates for planning (`planner_system_prompt`), extracting search facts (`executor_system_prompt`), and final synthesis (`final_system_prompt`).
- `code/graph.py`: StateGraph definition with `planner`, looping `executor` node, conditional `route` router, and `final_result` node.
- `code/main.py`: Rich CLI REPL executing travel research queries and rendering Markdown reports.
- `code/image.png`: Compiled Mermaid workflow graph diagram.

## Architectural Workflow
```text
START ──> [planner] ──> [executor] <── (current_step < total_steps)
                            │
              (current_step >= total_steps)
                            ▼
                         [final] ──> END
```

## Key Patterns & Usage
### 1. Plan-and-Execute State Definition
```python
from typing import TypedDict

class State(TypedDict):
    user_request: str
    plan: list[str]
    current_step: int
    execution_result: list[str]
    final_result: str
```

### 2. Plan Parsing & Sanitization
The planner prompts the LLM for a 3-5 step numbered research plan, then sanitizes and cleans leading bullet/number markers:
```python
# Strip leading numbering and bullets
line = re.sub(r'^\d+[\.\)\-]?\s*', '', line)
line = re.sub(r'^[\-\*\•]\s*', '', line).strip()
steps.append(line)
```

### 3. Iterative Executor Loop with Tavily Search
```python
def route(state: State):
    if state['current_step'] < len(state['plan']):
        return "executor"
    return "final"

graph.add_edge(START, "planner")
graph.add_edge("planner", "executor")
graph.add_conditional_edges("executor", route, {"executor": "executor", "final": "final"})
graph.add_edge("final", END)
```

## Running
```bash
# Set TAVILY_API_KEY in day11/code/.env or root .env
cd day11/code && python main.py
```

