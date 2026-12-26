# Agentic AI (`ai-o-04-agenticai`)

[![Python Version](https://img.shields.io/badge/python-3.14-blue.svg)](https://python.org)
[![Framework](https://img.shields.io/badge/framework-LangChain%20v1%2B%20%7C%20LangGraph-orange.svg)](https://python.langchain.com/)
[![Package Manager](https://img.shields.io/badge/package%20manager-uv-purple.svg)](https://astral.sh/uv)

Hands-on, progressive curriculum and reference implementations for building autonomous, stateful, and secure AI Agents using modern **LangChain (v1+)**, **LangGraph**, **Ollama**, and external tool integrations.

---

## 📚 Curriculum & Module Overview

The repository is structured progressively from fundamental LLM prompting to advanced agentic workflows featuring state persistence, Human-in-the-Loop (HITL), and safety guardrails:

```text
ai-o-04-agenticai/
├── day1/   # Module 1: LLM Foundations & Providers (Ollama / OpenAI REPLs)
├── day2/   # Module 2: Tools & Function Calling (@tool, BaseTool, tool binding)
├── day3/   # Module 3: Tool Execution Loops & Interactive UIs (ReAct CLI & Streamlit)
├── day4/   # Module 4: Agent Abstractions & System Prompts (create_agent)
├── day5/   # Module 5: Agent Memory & Session Persistence (InMemorySaver, SqliteSaver)
├── day6/   # Module 6: Human-in-the-Loop (HITL), Guardrails & Custom Middleware
├── day7/   # Module 7: Database-Backed Agents & Enterprise Integrations
├── day8/   # Module 8: Production Controls, Rate Limiting & Enterprise HITL
├── day9/   # Module 9: Deterministic Workflows & Graph Orchestration (LangGraph)
├── day10/  # Module 10: Advanced LangGraph Orchestration, Loops & Stateful Chat
├── day11/  # Module 11: Plan-and-Execute Multi-Step Agents with Tavily Search
└── day12/  # Module 12: OpenAI Agents SDK, Local Ollama, Tools & Handoffs
```

| Module | Core Concepts | Highlights |
| :--- | :--- | :--- |
| **[Day 1](day1/)** | LLM Foundations & Providers | ChatOllama, dynamic OpenAI provider switching via `.env`, CLI REPL loops. |
| **[Day 2](day2/)** | Tools & Function Calling | `@tool` decorator, `BaseTool` subclassing, schema inspection, LLM tool binding (`bind_tools`). |
| **[Day 3](day3/)** | Tool Execution Loops & UIs | Manual ReAct message loops (`ToolMessage`), Rich terminal formatting, Streamlit Web Chatbot. External tools: Weather, yfinance, Jokes, Currency. |
| **[Day 4](day4/)** | High-Level Agent Abstractions | `langchain.agents.create_agent`, persona-driven system prompts, REST API tool integration. |
| **[Day 5](day5/)** | Stateful Agents & Persistence | Short-term conversational memory (`InMemorySaver`), thread session isolation (`thread_id`), SQLite long-term persistence (`SqliteSaver`). |
| **[Day 6](day6/)** | HITL, Guardrails & Middleware | `HumanInTheLoopMiddleware` with interrupt/approval loops, `PIIMiddleware` redaction, custom lifecycle hooks (`AgentMiddleware`). |
| **[Day 7](day7/)** | Enterprise & DB Integrations | Relational MySQL database agent, schema CRUD tools, domain business rules (order policies), rich terminal support REPL. |
| **[Day 8](day8/)** | Production Controls & Rate Limiting | Sliding-window `RateLimitMiddleware` (with `jump_to='end'`), multi-action HITL approvals for write tools (`place_order`, `cancel_order`). |
| **[Day 9](day9/)** | Graph Workflows & Orchestration | `StateGraph`, `TypedDict` state, sequential execution pipelines, conditional branching routers, and Mermaid PNG visualization. |
| **[Day 10](day10/)** | Loops, Reducers & Graph Agents | Cyclic graph loops, state accumulation with `Annotated[list, add]`, stateful chat with `InMemorySaver`, and tool-calling feedback graphs. |
| **[Day 11](day11/)** | Plan-and-Execute with Web Search | Multi-step research planning, iterative execution loop with live Tavily Web Search, and report synthesis. |
| **[Day 12](day12/)** | OpenAI Agents SDK & Handoffs | `openai-agents` lightweight framework, local Ollama via `AsyncOpenAI`, `@function_tool`, `SQLiteSession`, and multi-agent triage handoffs. |

---

## 🚀 Quickstart & Installation

### 1. Prerequisites

- **Python 3.14+**
- **[uv](https://docs.astral.sh/uv/)** (recommended) or `pip`
- **[Ollama](https://ollama.ai)** running locally

Pull the local models used in the examples:
```bash
ollama serve
ollama pull llama3.2:3b
ollama pull qwen2.5:3b
ollama pull qwen2.5:7b
```

### 2. Environment Setup

Clone the repository and install dependencies using `uv`:
```bash
# Sync dependencies
uv sync

# Activate the virtual environment
source .venv/bin/activate
```

*(Alternatively, using standard virtual environments)*:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 3. Environment Variables

Create a `.env` file in the project root:
```env
# Provider Configuration ('ollama' or 'openai')
PROVIDER=ollama
MODEL_PROVIDER=ollama

# Model Configurations
MODEL=llama3.2:3b
OLLAMA_MODEL=llama3.2:3b

# OpenAI API Key (required only if PROVIDER=openai)
OPENAI_API_KEY=your_openai_api_key_here

# Optional API Keys for Day 3 Tools
OPENWEATHERMAP_API_KEY=your_openweathermap_api_key_here
OPENWEATHERMAP_URL=https://api.openweathermap.org/data/2.5/weather
JOKE_URL=https://official-joke-api.appspot.com/random_joke

# Database Configuration for Day 7 & Day 8 (MySQL)
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password_here
MYSQL_DB=customer_support_db

# Production Rate Limiting (Day 8)
MESSAGE_COUNT=50
MESSAGE_DURATION=100

# Tavily Search Configuration (Day 11)
TAVILY_API_KEY=your_tavily_api_key_here
```

---

## 💻 Running the Programs

### Module 1: Direct LLM Interaction
```bash
python day1/code/program1.py   # Basic Ollama prompt-response
python day1/code/program2.py   # Multi-provider CLI REPL (Ollama / OpenAI)
```

### Module 2: Tools & Function Calling
```bash
python day2/code/program3.py   # Custom tools via @tool decorator
python day2/code/program4.py   # Custom tools via BaseTool subclass
python day2/code/program5.py   # Model tool-calling with bind_tools
```

### Module 3: Tool Execution Loops & Interactive Interfaces
```bash
# ReAct CLI loop with rich markdown styling
python day3/program1.py

# Streamlit interactive web chatbot
streamlit run day3/program2.py
```

### Module 4: High-Level Agent Orchestration
```bash
python day4/agent_llm.py       # Basic create_agent with system prompts
python day4/agent_tools.py     # create_agent equipped with live tools
```

### Module 5: Agent Memory & Session Persistence
```bash
# In-memory session tracking
python day5/short-term.py

# Multi-session SQLite persistent agent (/sessions, /new, /switch)
cd day5/day5/code && python program4.py
```

### Module 6: Human-in-the-Loop, Guardrails & Middleware
```bash
# Human-in-the-Loop approval loop (e.g. file edit/delete confirmation)
python day6/program.py
python day6/program1.py

# Guardrails & PII redaction (email, credit cards)
python day6/program2.py

# Custom agent lifecycle logging middleware
python day6/program3.py
```

### Module 7: Database-Backed Customer Support Agent
```bash
# 1. Initialize MySQL database & sample data
mysql -u root -p < day7/code/schema.sql

# 2. Run the Customer Support Agent REPL
cd day7/code && python main.py
```

### Module 8: Production Controls, Rate Limiting & Enterprise HITL
```bash
# 1. Initialize MySQL database with place_order support
mysql -u root -p < day8/code/schema.sql

# 2. Run the Rate-Limited & Governed Customer Support Agent REPL
cd day8/code && python main.py
```

### Module 9: Deterministic Workflows & Graph Orchestration (LangGraph)
```bash
# 1. Run single-node greeting graph and export graph-1.png
python day9/test1.py

# 2. Run sequential multi-node graph (counting & summarization) and export graph-2.png
python day9/test2.py

# 3. Run conditional branching router graph and export graph-3.png
python day9/test3.py
```

### Module 10: Advanced LangGraph Loops, Stateful Chat & Tool-Calling Agents
```bash
# 1. Cyclic loop state graph (loop until target reached)
python day10/test3.py

# 2. Reducer state merging with Annotated[list, operator.add]
python day10/test4.py

# 3. Interactive conversational chat with short-term memory (InMemorySaver)
python day10/program7.py

# 4. Full graph-based agent with model tool-binding and tool execution loop
python day10/program8.py
```

### Module 11: Plan-and-Execute Multi-Step Agents with Tavily Search
```bash
# Run the Plan-and-Execute travel planner REPL
cd day11/code && python main.py
```

### Module 12: OpenAI Agents SDK & Multi-Agent Handoffs
```bash
python day12/program1.py       # OpenAI hosted model (gpt-4o) baseline
python day12/program2.py       # Local Ollama integration via AsyncOpenAI client override
python day12/program3.py       # Function calling with @function_tool
python day12/program4.py       # Ephemeral in-memory SQLiteSession
python day12/program5.py       # Persistent on-disk SQLiteSession (conversation.db)
python day12/program6.py       # Multi-agent handoff orchestration (triage -> billing/refund)
```

---

## 🛠️ Architecture Highlights

### Functional Tool Definitions
Docstrings and type hints are functional schema declarations used directly by LLMs:
```python
from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """
    Get current weather for a city.
    Args:
        city (str): Name of the city (e.g. Pune, Mumbai).
    """
    return f"Weather for {city}: 24°C, Clear"
```

### Human-in-the-Loop (HITL) Interruption
Pause execution when sensitive actions are requested and resume upon human approval:
```python
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.types import Command

agent = create_agent(
    model=model,
    tools=[delete_file],
    middleware=[HumanInTheLoopMiddleware(interrupt_on={"delete_file": True})],
    checkpointer=InMemorySaver(),
)

response = agent.invoke({"messages": [HumanMessage(content="Delete report.txt")]}, config=config)

if "__interrupt__" in response:
    # Handle user approval / rejection
    agent.invoke(Command(resume={"decisions": [{"type": "approve"}]}), config=config)
```

### Database Domain Tools with Business Guardrails
Encapsulate SQL queries inside tools that enforce business logic (e.g. order status restrictions):
```python
@tool
def cancel_order(order_id: str) -> str:
    """Cancels an order using order id."""
    order = database.get_order_by_id(order_id)
    if order['status'] in ['SHIPPED', 'DELIVERED', 'CANCELLED']:
        return f"Order in {order['status']} status cannot be cancelled."
    database.cancel_an_order(order_id)
    return "Cancelled successfully."
```

### Sliding-Window Rate Limiting Middleware
Intercept requests before they reach the model and terminate early with `jump_to="end"` if quotas are exceeded:
```python
class RateLimitMiddleware(AgentMiddleware):
    def before_agent(self, state, runtime):
        now = time.time()
        while self.timestamps and self.timestamps[0] < now - self.duration:
            self.timestamps.popleft()
        if len(self.timestamps) >= self.max_requests:
            return {
                "messages": [{"role": "assistant", "content": "Rate limit reached."}],
                "jump_to": "end"
            }
        self.timestamps.append(now)
        return None
```

### Deterministic StateGraph with Conditional Edges
Build branching orchestration workflows with explicit state schemas using LangGraph:
```python
from langgraph.graph import StateGraph, START, END

graph = StateGraph(State)
graph.add_node("get_number", get_number)
graph.add_node("even_node", even_node)
graph.add_node("odd_node", odd_node)

graph.add_edge(START, "get_number")
graph.add_conditional_edges("get_number", router, {"even": "even_node", "odd": "odd_node"})
graph.add_edge("even_node", END)
graph.add_edge("odd_node", END)
app = graph.compile()
```

### LangGraph Tool-Calling Agent Loop
Create cycles in a `StateGraph` where the model calls tools and receives execution results via state reducers (`Annotated[list, operator.add]`):
```python
def route(state: State):
    message = state['messages'][-1]
    return "tools" if hasattr(message, 'tool_calls') and message.tool_calls else "done"

graph = StateGraph(State)
graph.add_node("answer", answer)
graph.add_node("execute_tools", execute_tools)

graph.add_edge(START, "answer")
graph.add_conditional_edges("answer", route, {"tools": "execute_tools", "done": END})
graph.add_edge("execute_tools", "answer")  # Loop back to generate response
app = graph.compile(checkpointer=InMemorySaver())
```

### Plan-and-Execute Agent Loop (LangGraph & Tavily)
Decompose complex goals into discrete sub-steps, dynamically iterate through each using search tools, and produce a unified synthesis:
```python
def route(state: State):
    if state['current_step'] < len(state['plan']):
        return "executor"
    return "final"

graph = StateGraph(State)
graph.add_node("planner", planner)
graph.add_node("executor", executor)
graph.add_node("final", final_result)

graph.add_edge(START, "planner")
graph.add_edge("planner", "executor")
graph.add_conditional_edges("executor", route, {"executor": "executor", "final": "final"})
graph.add_edge("final", END)
app = graph.compile()
```

### Multi-Agent Handoffs (OpenAI Agents SDK)
Delegate specialized tasks across agents via first-class handoffs and local Ollama support:
```python
from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI

set_default_openai_client(AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama"))
set_tracing_disabled(True)

billing_agent = Agent(name="Billing Agent", instructions="Handle billing queries.")
refund_agent = Agent(name="Refund Agent", instructions="Process returns and refunds.")

triage_agent = Agent(
    name="Triage Agent",
    instructions="Route users to appropriate billing or refund agents.",
    handoffs=[billing_agent, refund_agent]
)

result = Runner.run_sync(triage_agent, "I need a refund for order #12345")
```

---

## 📖 Contributor & AI Agent Guidelines

For comprehensive global specifications, developer rules, and agent instructions, please consult [AGENTS.md](AGENTS.md). In addition, each daily module directory (`day1/` to `day12/`) contains its own dedicated, concise `AGENTS.md` for fast, targeted context.