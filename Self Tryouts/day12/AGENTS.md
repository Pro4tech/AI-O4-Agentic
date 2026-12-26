# Day 12: OpenAI Agents SDK & Multi-Agent Triage Workflows

## Overview
Introduces the **OpenAI Agents SDK (`openai-agents`)**. Explores building autonomous agents with both hosted OpenAI models (`gpt-4o`) and local Ollama models (via OpenAI-compatible `AsyncOpenAI` client). Demonstrates `@function_tool` registration, conversational memory with `SQLiteSession` (transient in-memory vs disk persistence `conversation.db`), and multi-agent coordination with triage router handoffs.

## File Structure
- `program1.py`: Baseline agent using `openai-agents` (`Agent`, `Runner.run_sync`) with `gpt-4o` and `.env`.
- `program2.py`: Connecting local Ollama models (`qwen2.5:3b`) using `AsyncOpenAI(base_url="http://localhost:11434/v1")`, `set_default_openai_client`, and `set_tracing_disabled(True)`.
- `program3.py`: Function calling with `@function_tool` decorators (`get_weather`, `get_stock_price`) bound to an Ollama-backed agent.
- `program4.py`: Ephemeral short-term memory using in-memory `SQLiteSession("session1")`.
- `program5.py`: Persistent long-term memory storing sessions to disk via `SQLiteSession("session1", "conversation.db")`.
- `program6.py`: Multi-agent handoff pattern: `triage_agent` routing user queries to specialized sub-agents (`billing_agent`, `refund_agent`) using `handoffs=[...]`.
- `conversation.db`: SQLite database storing conversational message history.
- `04-reflection.pdf`: Theoretical lecture notes on agent reflection and design patterns.

## Key Patterns & Usage
### 1. Local Ollama Integration with OpenAI Agents SDK
```python
from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI

ollama_client = AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
set_default_openai_client(ollama_client)
set_tracing_disabled(True)

agent = Agent(name="assistant", instructions="You are a helpful agent", model="qwen2.5:3b")
result = Runner.run_sync(starting_agent=agent, input="Hello")
print(result.final_output)
```

### 2. Tool Binding via `@function_tool`
```python
from agents import function_tool

@function_tool
def get_weather(city: str) -> str:
    """Get the current weather condition in the selected city."""
    return f"The current weather in {city} is rainy and 29°C."

agent = Agent(name="assistant", instructions="...", model="qwen2.5:3b", tools=[get_weather])
```

### 3. Session Persistence (`SQLiteSession`)
```python
from agents import SQLiteSession

# Ephemeral in-memory session:
session = SQLiteSession("session1")

# Long-term disk persistence:
session = SQLiteSession("session1", "conversation.db")

response = Runner.run_sync(starting_agent=agent, input=user_input, session=session)
```

### 4. Multi-Agent Triage Handoffs
```python
billing_agent = Agent(name="Billing agent", instructions="Handle billing queries.", model="gpt-4o")
refund_agent = Agent(name="Refund agent", instructions="Handle refund queries.", model="gpt-4o")

triage_agent = Agent(
    name="Triage agent",
    instructions="Route questions to Billing agent or Refund agent.",
    model="gpt-4o",
    handoffs=[billing_agent, refund_agent]
)

response = Runner.run_sync(starting_agent=triage_agent, input=query, session=session)
print(f"[{response.last_agent.name}]> {response.final_output}")
```

## Running
```bash
# Cloud OpenAI model execution
python day12/program1.py

# Local Ollama with OpenAI Agents SDK
python day12/program2.py
python day12/program3.py

# In-memory and disk session memory
python day12/program4.py
python day12/program5.py

# Multi-agent triage router
python day12/program6.py
```

