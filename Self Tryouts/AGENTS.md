# AGENTS.md - Agentic AI Repository Guide

Welcome to the **Agentic AI (`ai-o-04-agenticai`)** codebase. This repository contains the progressive curriculum, reference implementations, and hands-on projects for building Agentic AI applications using modern LangChain (v1+), LangGraph, Ollama, and external tool integrations.

This file serves as the definitive operational manual and architectural guide for AI coding agents (Antigravity, Claude, Cursor, Copilot, Aider, etc.) inspecting, maintaining, or expanding this repository. In addition, each module folder (`day1/` through `day12/`) contains its own dedicated `AGENTS.md` providing focused, lean, and module-specific deep-dive reference documentation.

---

## 1. Repository Overview & Mission

- **Repository Name:** `ai-o-04-agenticai`
- **Context:** Sunbeam Modular Agentic AI Curriculum
- **Primary Focus:** Progressive mastery of Agentic AI patterns:
  1. Direct LLM interaction (Ollama & OpenAI)
  2. Function calling, tool definitions (`@tool`, `BaseTool`), and tool binding
  3. ReAct loops and manual tool-execution message pipelines (`HumanMessage`, `AIMessage`, `ToolMessage`)
  4. Streamlit web interfaces and terminal UI with Rich
  5. High-level agent orchestration (`langchain.agents.create_agent`) with persona-based system prompts
  6. Conversational state management, short-term memory (`InMemorySaver`), and SQLite-backed long-term persistence (`SqliteSaver`)
  7. Human-in-the-loop (HITL) execution controls, guardrails / privacy redaction (`PIIMiddleware`), and custom agent lifecycle middleware (`AgentMiddleware`)
  8. Relational database-backed domain agents (MySQL schema integration, CRUD tools, business policy enforcement, and logging)
  9. Advanced Agent Production Controls (sliding-window rate limiting middleware `RateLimitMiddleware`, multi-action HITL approvals for write operations, and flow termination via `jump_to`)
  10. Deterministic Orchestration with LangGraph (`StateGraph`, `TypedDict` state schemas, sequential node pipelines, conditional routing edges, and Mermaid PNG graph compilation)
  11. Advanced LangGraph Patterns (cyclic graph loops, reducer state accumulation with `Annotated[list, add]`, LLM-integrated graphs, stateful chat agents with `InMemorySaver`, and tool-calling execution loops)
  12. Plan-and-Execute Agent Pattern with Live Web Search (multi-step planning, iterative executor loop with `langchain-tavily`, state transitions, and final synthesis)
  13. OpenAI Agents SDK & Multi-Agent Collaboration (`openai-agents` runtime, local Ollama bridging via `AsyncOpenAI`, `@function_tool`, `SQLiteSession`, and multi-agent handoffs)

---

## 2. Directory Structure & Module Progression

```text
pritesh_ai/
├── AGENTS.md                   # AI Agent guidance and repository documentation (this file)
├── README.md                   # Project introductory README & hands-on tutorial guide
├── pyproject.toml              # UV / PEP 621 project configuration and dependencies
├── uv.lock                     # Deterministic dependency lockfile
├── .python-version             # Targeted Python version (3.14)
├── main.py                     # Root entry point
│
├── day1/                       # Module 1: LLM Foundations & Providers
│   ├── code/
│   │   ├── program1.py         # Basic ChatOllama prompt-response invocation
│   │   └── program2.py         # Multi-provider CLI REPL (Ollama / OpenAI via .env)
│   └── notes/
│       └── introduction.pdf    # Theoretical lecture notes
│
├── day2/                       # Module 2: Tools & Function Calling Foundations
│   └── code/
│       ├── program1.py         # Dynamic model loading via init_chat_model()
│       ├── program2.py         # ChatOllama prompt loop
│       ├── program3.py         # Defining custom tools using @tool decorator & invocation
│       ├── program4.py         # Defining custom tools by subclassing BaseTool
│       └── program5.py         # Binding tools to LLM (bind_tools) & parsing tool_calls
│
├── day3/                       # Module 3: Tool Execution Loops & Interactive Interfaces
│   ├── tools.py                # Reusable production tools (OpenWeatherMap, yfinance, jokes, currency)
│   ├── code.py                 # Manual tool execution loop prototype
│   ├── program1.py             # Full ReAct CLI agent loop with Rich console formatting
│   └── program2.py             # Streamlit-based interactive Chatbot web UI
│
├── day4/                       # Module 4: Agent Abstractions & System Prompts
│   ├── tools.py                # Time, local quotes, and ZenQuotes REST API tools
│   ├── agent_llm.py            # create_agent() with system prompt & role separation
│   └── agent_tools.py          # create_agent() equipped with external tools (Qwen 2.5 3B)
│
├── day5/                       # Module 5: Agent Memory & Session Persistence
│   ├── short-term.py           # Short-term conversational memory with InMemorySaver
│   ├── sqlite-memory.py        # SQLite session table initial integration
│   └── day5/                   # Structured module package
│       ├── notes/
│       │   └── introduction.pdf
│       └── code/
│           ├── memory.db       # SQLite checkpoint and session storage database
│           ├── program1.py     # Stateless agent baseline
│           ├── program2.py     # In-memory short-term memory with thread_id config
│           ├── program3.py     # Multi-session CLI agent (/sessions, /new, /switch) in-memory
│           └── program4.py     # Full multi-session persistent agent with SqliteSaver
│
├── day6/                       # Module 6: Human-in-the-Loop (HITL), Guardrails & Custom Middleware
│   ├── program.py              # HITL approval workflow with HumanInTheLoopMiddleware (edit_file interrupt)
│   ├── program1.py             # Multi-tool HITL agent with interrupt_on (delete_file, send_email)
│   ├── program2.py             # Privacy protection & data redaction using PIIMiddleware (email, credit_card)
│   └── program3.py             # Custom lifecycle interception via AgentMiddleware subclassing
│
├── day7/                       # Module 7: Database-Backed Agents & Enterprise Integrations
│   ├── notes/
│   │   └── 01-ReAct.pdf        # Theoretical notes on ReAct and DB Agent design
│   └── code/
│       ├── schema.sql          # MySQL database schema (customers, orders, order_items) & seed data
│       ├── database.py         # MySQL connection pooling & CRUD utility functions
│       ├── config.py           # App configuration & dual stream/file logger setup
│       ├── tools.py            # LangChain @tool definitions with business rule guardrails
│       ├── agent.py            # Customer Support Agent definition & system prompt rules
│       ├── main.py             # Rich terminal CLI customer support chat loop
│       └── README.md           # MySQL installation and database setup instructions
│
├── day8/                       # Module 8: Production Controls, Rate Limiting & Enterprise HITL
│   ├── notes/
│   │   └── 02-HITL.pdf         # Theoretical lecture notes on HITL & production governance
│   └── code/
│       ├── schema.sql          # Seed schema with place_order stored procedures/tables
│       ├── database.py         # Enhanced database operations including order creation
│       ├── config.py           # Configs with rate limit (MESSAGE_COUNT, MESSAGE_DURATION)
│       ├── middleware.py       # Custom sliding-window RateLimitMiddleware with jump_to='end'
│       ├── tools.py            # Read/write tools (find_customer, cancel_order, place_order)
│       ├── agent.py            # Agent combining RateLimitMiddleware & multi-action HITL
│       ├── main.py             # Production CLI REPL handling interrupts & rate-limit responses
│       └── README.md           # Environment & database setup instructions
│
├── day9/                       # Module 9: Deterministic Workflows & Graph Orchestration (LangGraph)
│   ├── test1.py                # Single-node StateGraph greeting pipeline with Mermaid PNG rendering
│   ├── test2.py                # Multi-node sequential StateGraph pipeline (count words -> summarize)
│   ├── test3.py                # Conditional branching StateGraph with dynamic router functions
│   ├── graph-1.png             # Compiled diagram for single-node StateGraph
│   ├── graph-2.png             # Compiled diagram for sequential StateGraph
│   └── graph-3.png             # Compiled diagram for conditional branching StateGraph
│
├── day10/                      # Module 10: Advanced LangGraph Orchestration, Loops & Stateful Chat
│   ├── test1.py                # Sequential multi-node pipeline with diagram generation
│   ├── test2.py                # Conditional branching graph (even/odd router)
│   ├── test3.py                # Cyclic loop graph (conditional feedback edge until target reached)
│   ├── test4.py                # State accumulation via Annotated[list, operator.add] reducer
│   ├── program1.py             # Sequential two-node StateGraph message transform
│   ├── program2.py             # Conditional router StateGraph
│   ├── program3.py             # Cyclic loop StateGraph with conditional exit
│   ├── program4.py             # Annotated list state management with size guardrails
│   ├── program5.py             # LLM-driven single-node StateGraph (Ollama Qwen 2.5 7B)
│   ├── program6.py             # Stateful LLM graph with short-term memory (InMemorySaver)
│   ├── program7.py             # Interactive conversational chat REPL with InMemorySaver
│   └── program8.py             # Full graph-based agent with bind_tools and tool-execution cycle
│
└── day11/                      # Module 11: Plan-and-Execute Multi-Step Agents with Tavily Search
    ├── AGENTS.md               # Lean module guide for Plan-and-Execute pattern
    └── code/
        ├── state.py            # State TypedDict (user_request, plan, current_step, results)
        ├── prompts.py          # Planner, executor extraction, and final synthesis prompts
        ├── graph.py            # StateGraph with planner, looping executor, and finalizer
        ├── main.py             # Rich interactive CLI travel planner
        └── image.png           # Compiled workflow graph diagram
│
└── day12/                      # Module 12: OpenAI Agents SDK & Multi-Agent Collaboration
    ├── AGENTS.md               # Lean module guide for OpenAI Agents SDK & handoffs
    ├── program1.py             # Basic OpenAI Agents SDK with hosted gpt-4o
    ├── program2.py             # Local Ollama client setup via AsyncOpenAI & set_default_openai_client
    ├── program3.py             # Function calling with @function_tool on Ollama agent
    ├── program4.py             # Ephemeral short-term memory with in-memory SQLiteSession
    ├── program5.py             # Long-term session persistence with SQLiteSession("session1", "conversation.db")
    ├── program6.py             # Multi-agent handoff orchestration (triage_agent -> billing / refund)
    ├── conversation.db         # Persistent SQLite session database
    └── 04-reflection.pdf       # Theoretical lecture notes on reflection & agent design
```

---

## 3. Technology Stack & Key Dependencies

| Component | Technology | Description |
| :--- | :--- | :--- |
| **Language** | Python `^3.14` | Configured via `.python-version` and `pyproject.toml` |
| **Package Manager** | `uv` | High-performance Python package manager (`uv.lock` present) |
| **Agent Framework** | `langchain` (`>=1.3.18`), `openai-agents` (`>=0.22.2`) | Agent abstractions, chat models, tool decorators, and OpenAI Agents SDK |
| **Orchestration / State** | `langgraph` / `langgraph-checkpoint-sqlite` (`>=3.1.1`) | SQLite & In-memory persistence for agent checkpoints and interrupts |
| **Agent Middleware** | `langchain.agents.middleware` | Built-in HITL, PII redaction, and custom lifecycle middleware hooks |
| **Local LLM Runtime** | `langchain-ollama` (`>=1.1.0`), `openai.AsyncOpenAI` | Primary local provider (`llama3.2:3b`, `qwen2.5:3b`, `qwen2.5:7b`) |
| **Cloud LLM Runtime** | `langchain-openai` (`>=1.6.0`), `openai` | Hosted models provider (`gpt-4`, `gpt-4o`) |
| **Web Search** | `langchain-tavily` (`>=0.2.18`) | Live internet search for research and planning steps |
| **Web UI** | `streamlit` (`>=1.63.0`) | Interactive web applications (`day3/program2.py`) |
| **Terminal UI** | `rich` (`>=15.0.0`) | Formatted markdown rendering and colored CLI output |
| **External APIs** | `yfinance` (`>=1.7.0`), `requests` | Market stock prices, live weather, quotes |
| **Configuration** | `python-dotenv` (`>=0.9.9`) | Environment variable configuration via `.env` |

---

## 4. Environment Configuration (`.env`)

Applications in this repository rely on `dotenv.load_dotenv()` to read configurations from a root or local `.env` file. When configuring an environment, create a `.env` file in the root or module directory with the following variables:

```env
# Provider Configuration ('ollama' or 'openai')
PROVIDER=ollama
MODEL_PROVIDER=ollama

# Model Names
MODEL=llama3.2:3b
OLLAMA_MODEL=llama3.2:3b

# OpenAI Configuration (if PROVIDER=openai)
OPENAI_API_KEY=your_openai_api_key_here

# Weather Tool Configuration (day3/tools.py)
OPENWEATHERMAP_API_KEY=your_openweathermap_api_key_here
OPENWEATHERMAP_URL=https://api.openweathermap.org/data/2.5/weather

# Joke Tool Configuration (day3/tools.py)
JOKE_URL=https://official-joke-api.appspot.com/random_joke

# Database Configuration (day7 & day8)
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DB=customer_support_db

# Production Rate Limiting (day8)
MESSAGE_COUNT=50
MESSAGE_DURATION=100

# Tavily Search Configuration (day11)
TAVILY_API_KEY=your_tavily_api_key_here
```

---

## 5. Local Setup & Execution Guide

### 5.1 Environment Initialization
Using `uv` (recommended):
```bash
# Sync environment dependencies from pyproject.toml & uv.lock
uv sync

# Activate the virtual environment
source .venv/bin/activate
```

Using standard Python `venv`:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 5.2 Ollama Prerequisites
Ensure Ollama daemon is running with required models installed:
```bash
ollama serve
ollama pull llama3.2:3b
ollama pull qwen2.5:3b
ollama pull qwen2.5:7b
```

### 5.3 Running Programs by Day

- **Day 1 (Basic Prompting):**
  ```bash
  python day1/code/program1.py
  python day1/code/program2.py
  ```

- **Day 2 (Tools & Tool Binding):**
  ```bash
  python day2/code/program3.py   # Test @tool decorator
  python day2/code/program4.py   # Test BaseTool subclass
  python day2/code/program5.py   # Test LLM tool-calling invocation
  ```

- **Day 3 (ReAct CLI & Streamlit Web UI):**
  ```bash
  # CLI Agent with Rich Markdown rendering
  python day3/program1.py

  # Streamlit Web App
  streamlit run day3/program2.py
  ```

- **Day 4 (Agent Abstractions):**
  ```bash
  python day4/agent_llm.py       # Basic create_agent() with system prompt
  python day4/agent_tools.py     # create_agent() with bound tools
  ```

- **Day 5 (Stateful & Persistent Agents):**
  ```bash
  # In-memory short-term memory agent
  python day5/short-term.py

  # Multi-session SQLite persistent agent
  cd day5/day5/code && python program4.py
  ```

- **Day 6 (Human-in-the-Loop, Guardrails & Middleware):**
  ```bash
  # HITL tool approval loop (edit_file / delete_file)
  python day6/program.py
  python day6/program1.py

  # Guardrails / PII Redaction
  python day6/program2.py

  # Custom Agent Lifecycle Middleware
  python day6/program3.py
  ```

- **Day 7 (Database-Backed Customer Support Agent):**
  ```bash
  # 1. Setup MySQL database schema & mock records
  mysql -u root -p < day7/code/schema.sql

  # 2. Configure credentials in day7/code/.env or root .env
  # 3. Run Customer Support Agent CLI
  cd day7/code && python main.py
  ```

- **Day 8 (Enterprise Agent with HITL & Rate Limiting):**
  ```bash
  # 1. Initialize schema with place_order stored procedures
  mysql -u root -p < day8/code/schema.sql

  # 2. Run governed agent CLI with RateLimitMiddleware and write approvals
  cd day8/code && python main.py
  ```

- **Day 9 (Deterministic Workflows & Graph Orchestration with LangGraph):**
  ```bash
  # Single-node StateGraph greeting
  python day9/test1.py

  # Multi-node sequential pipeline
  python day9/test2.py

  # Conditional branching and dynamic router
  python day9/test3.py
  ```

- **Day 10 (Advanced LangGraph Loops, Stateful Chat & Tool-Calling Agents):**
  ```bash
  # Multi-node pipelines and cyclic loops
  python day10/test3.py          # Cyclic looping with conditional router
  python day10/test4.py          # Annotated[list, operator.add] state merging

  # Stateful LLM graphs and conversational memory
  python day10/program6.py       # Session-backed short-term memory with InMemorySaver
  python day10/program7.py       # Interactive terminal chat app

  # Graph-based tool-calling agent loop
  python day10/program8.py       # Full LangGraph agent with tool-calling and conditional feedback
  ```

- **Day 11 (Plan-and-Execute Agent with Tavily Search):**
  ```bash
  # Run the travel planner REPL
  cd day11/code && python main.py
  ```

- **Day 12 (OpenAI Agents SDK & Multi-Agent Handoffs):**
  ```bash
  python day12/program1.py       # OpenAI hosted model (gpt-4o) baseline
  python day12/program2.py       # Local Ollama integration via AsyncOpenAI override
  python day12/program3.py       # Function calling with @function_tool
  python day12/program4.py       # Ephemeral in-memory SQLiteSession
  python day12/program5.py       # Persistent on-disk SQLiteSession (conversation.db)
  python day12/program6.py       # Multi-agent handoff orchestration (triage -> billing/refund)
  ```

---

## 6. Architectural Patterns & Core Conventions

### 6.1 Tool Definition Guidelines
When creating tools for LangChain models, docstrings and type annotations are **functional code** because the LLM uses them to generate schemas and arguments:

```python
from langchain.tools import tool

@tool
def sample_tool(param: str) -> str:
    """
    Description: Clear summary of what this tool accomplishes.
    Args:
        param (str): Precise explanation of what this input represents.
    Returns:
        str: Description of the return format.
    """
    # Tool logic here
    return f"Result for {param}"
```

### 6.2 Manual Tool Execution Loop (Day 3 Pattern)
```python
# 1. Bind tools to the model
llm_with_tools = llm.bind_tools(tools)

# 2. Invoke model with message history
response = llm_with_tools.invoke(messages)

# 3. Check for tool_calls
if hasattr(response, 'tool_calls') and len(response.tool_calls) > 0:
    for tool_call in response.tool_calls:
        tool_fn = tools_by_name[tool_call['name']]
        result = tool_fn.invoke(tool_call['args'])
        messages.append(ToolMessage(content=str(result), tool_call_id=tool_call['id']))
    
    # 4. Final call with tool responses appended
    final_response = llm_with_tools.invoke(messages)
```

### 6.3 High-Level Agent Pattern (Day 4 & 5 Pattern)
```python
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.sqlite import SqliteSaver

model = init_chat_model(model="qwen2.5:3b", model_provider="ollama", temperature=0.3)

with SqliteSaver.from_conn_string("memory.db") as checkpointer:
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt="You are a helpful assistant.",
        checkpointer=checkpointer
    )
    # Invoke with thread_id for conversation state isolation
    config = {"configurable": {"thread_id": "session_id"}}
    result = agent.invoke({"messages": [HumanMessage(content="Hello")]}, config=config)
```

### 6.4 Human-in-the-Loop (HITL) & Middleware Pattern (Day 6 Pattern)
```python
from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware, PIIMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

agent = create_agent(
    model=model,
    tools=[sensitive_tool],
    system_prompt="You are a secure assistant.",
    checkpointer=InMemorySaver(),
    middleware=[
        HumanInTheLoopMiddleware(interrupt_on={"sensitive_tool": True}),
        PIIMiddleware("email", strategy="redact", apply_to_input=True, apply_to_output=True)
    ]
)

response = agent.invoke({"messages": [HumanMessage(content="Run sensitive task")]}, config=config)

if "__interrupt__" in response:
    # Inspect action request and prompt user for decision
    decision = {"type": "approve"} # or {"type": "reject", "message": "User rejected"}
    response = agent.invoke(Command(resume={"decisions": [decision]}), config=config)
```

### 6.5 Database-Backed Domain Agent Pattern (Day 7 Pattern)
```python
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

# Encapsulate database queries inside @tool functions with explicit domain rules
# (e.g. order status checks preventing cancellation of SHIPPED/DELIVERED items)
agent = create_agent(
    model=model,
    tools=[find_customer, find_customer_orders, find_order_details, cancel_order],
    system_prompt="""
    You are a customer support agent.
    - Always query tools for data; never hallucinate IDs or orders.
    - Never expose raw SQL or internal tool names to users.
    """,
    checkpointer=InMemorySaver()
)
```

### 6.6 Sliding-Window Rate Limiting & Flow Interception (Day 8 Pattern)
```python
from langchain.agents.middleware import AgentMiddleware
from collections import deque
import time

class RateLimitMiddleware(AgentMiddleware):
    def __init__(self, max_requests=5, duration=60):
        super().__init__()
        self.max_requests = max_requests
        self.duration = duration
        self.timestamps: deque[float] = deque()

    def before_agent(self, state, runtime):
        now = time.time()
        while self.timestamps and self.timestamps[0] < now - self.duration:
            self.timestamps.popleft()
        if len(self.timestamps) >= self.max_requests:
            return {
                "messages": [{"role": "assistant", "content": "Rate limit reached. Please wait."}],
                "jump_to": "end"
            }
        self.timestamps.append(now)
        return None
```

### 6.7 Deterministic LangGraph StateGraph & Conditional Routing (Day 9 Pattern)
```python
from typing import TypedDict
from langgraph.graph import START, END, StateGraph

class GraphState(TypedDict):
    number: int
    result: str

def router(state: GraphState) -> str:
    return "even_path" if state["number"] % 2 == 0 else "odd_path"

graph = StateGraph(GraphState)
graph.add_node("even_node", lambda s: {"result": "even"})
graph.add_node("odd_node", lambda s: {"result": "odd"})

graph.add_conditional_edges(
    START,
    router,
    {"even_path": "even_node", "odd_path": "odd_node"}
)
graph.add_edge("even_node", END)
graph.add_edge("odd_node", END)
app = graph.compile()
```

### 6.8 LangGraph Tool-Calling Agent Loop with State Reducers (Day 10 Pattern)
```python
from typing import TypedDict, Annotated
from operator import add
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

class AgentState(TypedDict):
    messages: Annotated[list, add]

def call_model(state: AgentState):
    response = model.invoke(state["messages"])
    return {"messages": [response]}

def should_continue(state: AgentState):
    last_message = state["messages"][-1]
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return "end"

graph = StateGraph(AgentState)
graph.add_node("agent", call_model)
graph.add_node("tools", execute_tools)

graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", should_continue, {"tools": "tools", "end": END})
graph.add_edge("tools", "agent")  # Cycle back to LLM to summarize tool response

app = graph.compile(checkpointer=InMemorySaver())
```

### 6.9 Plan-and-Execute Agent Pattern with Dynamic Loop (Day 11 Pattern)
```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class PlanState(TypedDict):
    user_request: str
    plan: list[str]
    current_step: int
    execution_result: list[str]
    final_result: str

def route(state: PlanState):
    if state['current_step'] < len(state['plan']):
        return "executor"
    return "final"

graph = StateGraph(PlanState)
graph.add_node("planner", planner)
graph.add_node("executor", executor)
graph.add_node("final", final_result)

graph.add_edge(START, "planner")
graph.add_edge("planner", "executor")
graph.add_conditional_edges("executor", route, {"executor": "executor", "final": "final"})
graph.add_edge("final", END)
app = graph.compile()
```

### 6.10 OpenAI Agents SDK & Multi-Agent Handoffs Pattern (Day 12 Pattern)
```python
from agents import Agent, Runner, function_tool, SQLiteSession, set_default_openai_client, set_tracing_disabled
from openai import AsyncOpenAI

# 1. (Optional) Configure local Ollama client & disable hosted tracing
set_default_openai_client(AsyncOpenAI(base_url="http://localhost:11434/v1", api_key="ollama"))
set_tracing_disabled(True)

# 2. Specialized sub-agents with tools
@function_tool
def process_refund(order_id: str) -> str:
    """Processes refund for an order."""
    return f"Refund processed for {order_id}"

refund_agent = Agent(name="Refund Agent", instructions="Handle refund requests.", tools=[process_refund])
billing_agent = Agent(name="Billing Agent", instructions="Handle billing queries.")

# 3. Orchestrator triage agent with handoffs
triage_agent = Agent(
    name="Triage Agent",
    instructions="Analyze user request and route to specialized billing or refund agents.",
    handoffs=[billing_agent, refund_agent]
)

# 4. Synchronous execution with SQLite session persistence
session = SQLiteSession("user_session", "conversation.db")
result = Runner.run_sync(triage_agent, "I want a refund for #101", session=session)
print(result.final_output)
```

---

## 7. Rules & Instructions for AI Coding Agents

When working on this repository, AI agents must adhere to the following principles:

1. **Respect Educational Progression:**
   - Do not refactor earlier modules (e.g., `day1` or `day2`) to use higher-level abstractions from later modules (e.g., `create_agent`, `SqliteSaver`, or `HumanInTheLoopMiddleware`). Each day intentionally demonstrates a specific pedagogical step.
2. **Preserve Comments & Docstrings:**
   - Teaching comments, docstrings explaining LLM concepts, and commented alternative approaches are pedagogical assets. Do not delete them.
3. **Handle Missing Configurations Gracefully:**
   - If an API key or environment variable is missing (e.g., `OPENWEATHERMAP_API_KEY`), provide informative fallback behavior or default messages rather than crashing.
4. **Environment Isolation:**
   - When introducing new dependencies, record them in `pyproject.toml` (and regenerate `uv.lock` if using `uv add`).
5. **Path Awareness:**
   - Note that SQLite database paths and local imports in subdirectories (like `day5/day5/code/program4.py` referencing `DB_FILE = "memory.db"`) depend on current working directory context. Maintain relative path compatibility.
6. **Next Steps (Day 6+ / Day 7):**
   - Follow existing conventions: cleanly separated code files, detailed tool docstrings, `.env` parameterization, and companion notes if applicable.

