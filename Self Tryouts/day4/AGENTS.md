# Day 4: Agent Abstractions & System Prompts

## Overview
Transitions from manual tool loops to LangChain's higher-level agent abstraction (`langchain.agents.create_agent`). Covers persona definition via system prompts and automatic tool selection/invocation.

## File Structure
- `tools.py`: Helper tools (`get_current_time`, `get_quote` from local list, `get_daily_quote` from ZenQuotes REST API).
- `agent_llm.py`: High-level agent orchestration using `create_agent` with role separation (`system`, `user`, `assistant`, `tool`).
- `agent_tools.py`: Tool-equipped agent using `create_agent(model, tools, system_prompt)` running with `qwen2.5:3b`.

## Key Patterns & Usage
### High-Level Agent Creation
```python
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

model = init_chat_model(model="qwen2.5:3b", model_provider="ollama", temperature=0.3)

agent = create_agent(
    model=model,
    tools=[get_current_time, get_daily_quote],
    system_prompt="You are a helpful assistant with time and quote tools."
)

result = agent.invoke({"messages": [HumanMessage(content="What time is it?")]})
print(result["messages"][-1].content)
```

## Running
```bash
python day4/agent_llm.py
python day4/agent_tools.py
```

