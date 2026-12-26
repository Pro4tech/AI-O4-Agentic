# Agentic AI (`ai-o-04-agenticai`)

[![Python Version](https://img.shields.io/badge/python-3.14-blue.svg)](https://python.org)
[![Frameworks](https://img.shields.io/badge/frameworks-LangChain%20%7C%20LangGraph%20%7C%20OpenAI%20Agents%20SDK%20%7C%20CrewAI%20%7C%20MS%20Agent%20Framework-orange.svg)](https://python.langchain.com/)
[![Protocols & Storage](https://img.shields.io/badge/infra-MCP%20%7C%20ChromaDB%20%7C%20Pinecone%20%7C%20MySQL%20%7C%20RabbitMQ-purple.svg)](https://modelcontextprotocol.io/)
[![Ollama](https://img.shields.io/badge/local%20LLM-Ollama-black.svg)](https://ollama.ai)

Hands-on, progressive 31-day curriculum and reference implementations for building autonomous, stateful, multi-agent, RAG-enabled, event-driven, and production-ready AI Agents using **LangChain**, **LangGraph**, **OpenAI Agents SDK**, **Microsoft Agent Framework**, **CrewAI**, **MCP (Model Context Protocol)**, **ChromaDB / Pinecone**, **MySQL**, **RabbitMQ**, and **Ollama**.

---

## 📚 Curriculum & Module Overview

The repository progresses from fundamental LLM prompting and tool calling to graph orchestration, multi-agent patterns, authenticated MCP services, multimodal RAG, event-driven messaging, durable checkpointing, and cloud deployment:

```text
ai-o-04-agenticai/
├── day1/         # Module 1:  LLM Foundations & Providers (Ollama / OpenAI REPLs)
├── day2/         # Module 2:  Tools & Function Calling (@tool, BaseTool, bind_tools)
├── day3/         # Module 3:  Multi-Tool Execution Loops & UIs (Rich CLI & Streamlit)
├── day4/         # Module 4:  High-Level Agent Abstractions (create_agent & system prompts)
├── day5/         # Module 5:  Agent Memory & Session Persistence (InMemorySaver, SqliteSaver)
├── day6/         # Module 6:  HITL, PII Redaction & Custom AgentMiddleware
├── day7/         # Module 7:  ReAct Customer Support Agent (MySQL Backend)
├── day8/         # Module 8:  Production Controls: Rate Limiting & Enterprise HITL
├── day9/         # Module 9:  LangGraph Foundations (StateGraph, Branching & Mermaid PNG)
├── day10/        # Module 10: LangGraph Reducers, Cycles, Memory & Tool-Calling Graphs
├── day11/        # Module 11: Plan-and-Execute Travel Planner (LangGraph + Tavily Search)
├── day12/        # Module 12: Reflection Notes & OpenAI Agents SDK Fundamentals
├── day13/        # Module 13: Reflection Pattern — Iterative GitHub PR Reviewer
├── day14/        # Module 14: Self-Consistency & Multi-Agent Group Chat
├── day15/        # Module 15: Routing Pattern — Healthcare Navigator (MySQL + Hybrid Agents)
├── day16/        # Module 16: Model Context Protocol (MCP) Basics (Tools, Resources, Prompts)
├── day17/        # Module 17: MCP Transports (stdio / Streamable HTTP) & Agent Integration
├── day18/        # Module 18: Secured MCP + FastAPI JWT Auth + MySQL MCP Server
├── day19/        # Module 19: Agentic RAG with ChromaDB & Watchdog File Ingestion
├── day20/        # Module 20: Multimodal PDF RAG (Text/Tables/Images) & Vector Store CRUD
├── day21/        # Module 21: Microsoft Agent Framework (Ollama, Streaming, Sessions, Tools)
├── day22/        # Module 22: Multi-Agent Collaboration & Supervisor Pattern (Notes)
├── day23/        # Module 23: Supervisor / Magentic Multi-Agent Travel Planner
├── day24/        # Module 24: CrewAI Fundamentals (Agents, Tasks, Crews, Ollama, Tools)
├── day25/        # Module 25: Evaluator-Optimizer Notes & ChromaDB RAG Baseline
├── day26/        # Module 26: Agentic RAG Evaluator-Optimizer (CrewAI + Pinecone / ChromaDB)
├── day27/        # Module 27: Hierarchical Agents Setup & Equity Research Prototype
├── day28/        # Module 28: Hierarchical Multi-Agent CrewAI (Process.hierarchical)
├── day29/        # Module 29: Event-Driven Smart Home Agents (RabbitMQ Pub/Sub + Streamlit)
├── Day30/        # Module 30: Checkpoint Pattern (LangGraph & OpenAI Agents SDK Persistence)
├── day31/        # Module 31: Production Deployment (EC2/Nginx/systemd) & RAGAS Evaluation (Notes)
└── self_tryout/  # Personal practice workspace with uv project (pyproject.toml, Days 1–27)
```

| Module | Core Concepts | Frameworks / Services | Highlights |
| :--- | :--- | :--- | :--- |
| **[Day 1](day1/)** | LLM Foundations & Providers | LangChain, Ollama / OpenAI | `ChatOllama` one-shot prompt and `.env`-driven `PROVIDER` REPL switching (`ollama` / `openai`). |
| **[Day 2](day2/)** | Tools & Function Calling | LangChain, `init_chat_model` | `@tool` decorator, `BaseTool` subclassing, `bind_tools`, `ChatPromptTemplate` & `tool_call_id` round-trips, dict-based dispatch. |
| **[Day 3](day3/)** | Multi-Tool Loops & UIs | LangChain, Rich, Streamlit | External tools (OpenWeatherMap, `yfinance`, Joke API, currency conversion), multi-tool CLI loop, Streamlit chatbot UI. |
| **[Day 4](day4/)** | Agent Abstractions | LangChain `create_agent` | Replaces manual tool loops with `create_agent`, tuned `system_prompt` rules, `get_current_time` & ZenQuotes API tool. |
| **[Day 5](day5/)** | Stateful Agents & Memory | LangChain, LangGraph | Stateless vs. `InMemorySaver`, multi-session CLI (`/new`, `/sessions`, `/switch`), SQLite persistence (`SqliteSaver` + `sessions` table). |
| **[Day 6](day6/)** | HITL, Guardrails & Middleware | LangChain Middleware | `HumanInTheLoopMiddleware` (`__interrupt__` / `Command(resume=...)`), `PIIMiddleware` (email & credit card redaction), custom `LoggingMiddleware`. |
| **[Day 7](day7/)** | ReAct DB-Backed Agent | LangChain, MySQL, Rich | Modular Customer Support Agent (`config`/`database`/`tools`/`agent`/`main`) with MySQL CRUD and order-policy guardrails. |
| **[Day 8](day8/)** | Rate Limiting & Enterprise HITL | LangChain, MySQL, Rich | Sliding-window `RateLimitMiddleware` (`jump_to="end"`), transactional `place_order`, HITL approvals on write tools (`cancel_order`, `place_order`). |
| **[Day 9](day9/)** | LangGraph Foundations | LangGraph | `StateGraph`, `TypedDict` state, linear pipelines, conditional routing edges, Mermaid PNG exports (`program1.png`–`program3.png`). |
| **[Day 10](day10/)** | Reducers, Cycles & Graph Agents | LangGraph, Ollama | Cyclic self-loops, `Annotated[list, operator.add]` reducers, `InMemorySaver` on `StateGraph`, manual ReAct tool-calling feedback graph. |
| **[Day 11](day11/)** | Plan-and-Execute Pattern | LangGraph, Tavily Search | 3-node travel planner (`planner` → `executor` loop → `final_result`) with live Tavily web search and Rich Markdown output. |
| **[Day 12](day12/)** | Reflection & OpenAI Agents SDK | OpenAI Agents SDK, Ollama | Reflection PDF notes; playground covering `gpt-4o`, local Ollama `AsyncOpenAI`, `@function_tool`, `SQLiteSession`, and triage `handoffs`. |
| **[Day 13](day13/)** | Reflection Pattern (PR Review) | OpenAI Agents SDK, GitHub API | Automated PR reviewer/critic loop (`fetch_pull_request_diff` tool + `EvaluationFeedback` structured output) bounded by `MAX_ITERATIONS`. |
| **[Day 14](day14/)** | Self-Consistency & Group Chat | OpenAI Agents SDK, Pydantic | `simple/`: multi-model candidate generation + judge; `complex/`: async PM/Developer round-robin sprint writing `sprint_output.md`. |
| **[Day 15](day15/)** | Routing Pattern | OpenAI Agents SDK, LangChain, MySQL | Healthcare Navigator with `RoutingDecision` classifier dispatching to appointment, billing, records, medical info, and emergency handlers. |
| **[Day 16](day16/)** | MCP Basics | MCP SDK (`mcp[cli]>2`) | First `MCPServer` exposing `@app.tool()`, `@app.resource()`, and `@app.prompt()`, inspected by an async `stdio_client`. |
| **[Day 17](day17/)** | MCP Transports & Agents | MCP SDK, OpenAI Agents SDK | Product catalog MCP server, interactive stdio client, `MCPServerStreamableHttp` agent integration (`:8600/mcp`), and LLM-backed MCP tool. |
| **[Day 18](day18/)** | Secured MCP & Auth Chaining | FastMCP, FastAPI, PyJWT, MySQL | FastAPI `/login` JWT issuer (`:8001`) → JWT-verified `FastMCP` (`:8600/mcp`) → stdio `mysql_mcp_server` → OpenAI Agents SDK client. |
| **[Day 19](day19/)** | Agentic RAG & Auto-Ingestion | ChromaDB, Ollama, `watchdog` | Markdown IT KB ingestion (`OllamaEmbeddings`), live filesystem `watcher.py`, and OpenAI Agents SDK RAG CLI (`load_knowledge` tool). |
| **[Day 20](day20/)** | Multimodal PDF RAG & CRUD | ChromaDB, PyMuPDF, `pdfplumber`, Streamlit | Three subprojects: cited multimodal PDF RAG UI (`moondream` vision + `all-MiniLM-L6-v2`), PDF text/image extraction, and metadata-filtered vector store CRUD. |
| **[Day 21](day21/)** | Microsoft Agent Framework | `agent-framework-ollama` | Async `Agent` with `OllamaChatClient`: chat REPL, streaming (`stream=True`), JSON extraction, `create_session()`, and plain Python function tools. |
| **[Day 22](day22/)** | Multi-Agent & Supervisor (Notes) | Conceptual / Slides | PDF notes on multi-agent collaboration (`10-multi-agent-collaboration.pdf`) and Supervisor orchestration (`11-supervisor.pdf`). |
| **[Day 23](day23/)** | Supervisor / Magentic Pattern | MS Agent Framework, OpenAI, Tavily | `MagenticBuilder` multi-agent travel planner coordinating `budget`, `activity`, `flight`, and `hotel` specialist agents with `gpt-5`. |
| **[Day 24](day24/)** | CrewAI Fundamentals | CrewAI, Ollama / OpenAI | `Agent`, `Task`, `Crew.kickoff()`, local Ollama `crewai.LLM`, `@tool()` decorators, and `BaseTool` subclassing. |
| **[Day 25](day25/)** | Evaluator-Optimizer & RAG Base | LangChain, ChromaDB, HuggingFace | Evaluator-optimizer PDF notes plus modular `ingest.py` → `retriever.py` → `rag.py` IT knowledge-base pipeline (`docker`/`kubernetes`/`linux`). |
| **[Day 26](day26/)** | RAG Evaluator-Optimizer Loop | CrewAI, Pinecone / ChromaDB | Split `generator_crew` & `evaluator_crew` returning Pydantic `ExpectedResult` metrics; both Pinecone (`code/`) and ChromaDB (`code-chroma/`) variants. |
| **[Day 27](day27/)** | Hierarchical Agents (Prototype) | LangChain, Pydantic | Equity research schemas (`InvestmentRecommendation`), agent/task specs, SEC/DCF tools, and direct-LLM memo prototype. |
| **[Day 28](day28/)** | Hierarchical Multi-Agent Crew | CrewAI (`Process.hierarchical`), Rich | CIO `manager_agent` delegating to Equity Analyst and Risk Officer agents with task `context` chaining and structured Pydantic output. |
| **[Day 29](day29/)** | Event-Driven Agents | RabbitMQ, `pika`, OpenAI Agents SDK, Streamlit | Pub/Sub smart home (`sensor_agent` → `brain_agent` → `actuator_pattern`) over durable `home.events` topic exchange + live Streamlit dashboard. |
| **[Day 30](Day30/)** | Checkpoint Pattern | LangGraph, OpenAI Agents SDK, SQLite | Side-by-side persistence demos: LangGraph `InMemorySaver` & `SqliteSaver` (`checkpoints.db`) vs. OpenAI Agents SDK `RunState` JSON & `SQLiteSession`. |
| **[Day 31](day31/)** | Production Deployment & RAGAS | AWS EC2, Nginx, systemd, RAGAS | PDF guide covering EC2 hosting of Streamlit (`:8501`), reverse proxy/security groups, cost comparisons, and RAGAS evaluation metrics. |

---

## 🚀 Quickstart & Installation

### 1. Prerequisites

- **Python 3.14+** (for the root `uv` setup in [`self_tryout/`](self_tryout/)) or a Python 3.11+ virtual environment for individual day modules
- **[uv](https://docs.astral.sh/uv/)** (recommended) or `pip`
- **[Ollama](https://ollama.ai)** running locally for local LLM and embedding examples
- **Optional external services** (for specific modules):
  - **MySQL 8+** — required for `day7`, `day8`, `day15`, and `day18`
  - **Docker / Docker Compose** — required for RabbitMQ in `day29`
  - **API Keys** — OpenAI (`day1`, `day12`, `day14`, `day23`, `day24`), OpenWeatherMap (`day3`), Tavily (`day11`, `day23`), Pinecone (`day26/code`)

Pull the local Ollama models used across the modules:
```bash
ollama serve
ollama pull llama3.2:3b
ollama pull qwen2.5:7b
ollama pull qwen3.5:0.8b
ollama pull nomic-embed-text
ollama pull moondream          # Vision model for day20/code/rag
```

### 2. Environment Setup

Each day folder is self-contained (with local `requirements.txt` or module READMEs where extra packages are needed). You can either use a single shared virtual environment or reuse the `uv` workspace inside [`self_tryout/`](self_tryout/pyproject.toml):

```bash
# Option A: Use the uv environment defined in self_tryout/
cd self_tryout
uv sync
source .venv/bin/activate
```

```bash
# Option B: Create a virtual environment at the repo root and install core packages
python3 -m venv .venv
source .venv/bin/activate
pip install python-dotenv rich streamlit requests yfinance \
  langchain langchain-core langchain-ollama langchain-openai langchain-tavily \
  langchain-community langchain-text-splitters langchain-chroma langchain-huggingface \
  langgraph langgraph-checkpoint-sqlite \
  openai-agents pydantic httpx mysql-connector-python pymysql pyjwt fastapi uvicorn \
  "mcp[cli]>2.0" mysql-mcp-server watchdog pymupdf pdfplumber sentence-transformers \
  agent-framework-core agent-framework-ollama crewai pika \
  pinecone langchain-pinecone
```

> **Note:** Individual setup instructions are also available in:
> [`day7/code/README.md`](day7/code/README.md), [`day8/code/README.md`](day8/code/README.md), [`day18/code/readme.md`](day18/code/readme.md), [`day19/code/readme.md`](day19/code/readme.md), [`day21/code/readme.md`](day21/code/readme.md), [`day24/notes/notes.md`](day24/notes/notes.md), and [`day29/code/readme.md`](day29/code/readme.md).

### 3. Environment Variables

Most modules call `load_dotenv()` from their working directory (`dayN/code/.env`). Copy any module's `.env.example` / `env.example` where present, or configure the relevant variables below:

```env
# --- Core LLM Provider & Model (Days 1–3, 7–8, 11, 15, 21, 25–28) ---
PROVIDER=ollama
MODEL_PROVIDER=ollama
MODEL=qwen2.5:7b
OLLAMA_BASE_URL=http://localhost:11434/v1

# --- OpenAI API (Days 1, 12, 14, 23, 24) ---
OPENAI_API_KEY=your_openai_api_key_here

# --- External Tool APIs (Day 3) ---
OPENWEATHERMAP_API_KEY=your_openweathermap_api_key_here
OPENWEATHERMAP_URL=https://api.openweathermap.org/data/2.5/weather
JOKE_URL=https://official-joke-api.appspot.com/random_joke

# --- MySQL (Days 7, 8, 15, 18) ---
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password_here
MYSQL_DB=customer_support_db       # Day 7/8: customer_support_db | Day 15: healthcare_nav
MYSQL_DATABASE=mcp_demo            # Day 18 uses MYSQL_DATABASE

# --- Rate Limiting (Day 8) ---
MESSAGE_COUNT=50
MESSAGE_DURATION=100

# --- Tavily Web Search (Days 11, 23) ---
TAVILY_API_KEY=your_tavily_api_key_here

# --- Reflection PR Reviewer (Day 13) ---
REVIEWER_MODEL=qwen2.5:7b
CRITIC_MODEL=qwen2.5:7b
BASE_URL=http://localhost:11434/v1
MAX_ITERATIONS=3

# --- FastAPI JWT Auth for MCP (Day 18) ---
SECRET=your_jwt_secret_here
ALGORITHM=HS256

# --- RAG & Vector Stores (Days 19, 20, 25, 26) ---
LLM_MODEL=llama3.2:3b
EMBEDDING_MODEL=nomic-embed-text:latest
HF_MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2
CHROMA_DB=chroma_db
CHROMA_COLLECTION=it_support
CHROMA_COLLECTION_NAME=devops_docs
KNOWLEDGE_BASE=knowledge-base
KNOWLEDGE_SOURCE=./knowledge-source
CHUNK_SIZE=500
CHUNK_OVERLAP_SIZE=50

# --- Pinecone Variant (Day 26/code — note exact env var spelling) ---
PINCONE_API_KEY=your_pinecone_api_key_here
PINCONE_INDEX=your_index_name
PINCONE_NAMESPACE=default

# --- CrewAI Evaluator-Optimizer & Hierarchical (Days 26, 28) ---
GENERATOR_MODEL=qwen2.5:7b
EVALUATOR_MODEL=qwen2.5:7b
VERBOSE=true
```

---

## 💻 Running the Programs

> Many modules use local imports (`from config import ...`, `from tools import ...`) and relative file paths (`memory.db`, `graphs/`, `chroma_db/`, `logs/app.log`, `./data/`). Run commands from each module's directory as shown below.

### Days 1–4: LLM Foundations, Tools & `create_agent`
```bash
# Day 1: Direct LLM calls & multi-provider REPL
cd day1/code
python program1.py            # One-shot Ollama prompt
python program2.py            # Multi-provider REPL (PROVIDER=ollama|openai)

# Day 2: Tools & manual tool-calling progression
cd ../../day2/code
python program3.py            # @tool decorator
python program4.py            # BaseTool subclass
python program5.py            # bind_tools inspection
python program6.py            # Tool execution + ChatPromptTemplate
python program7.py            # tool_call_id message round-trip
python program8.py            # Dict-based tool dispatch

# Day 3: Multi-tool ReAct CLI & Streamlit UI
cd ../../day3/code
python program1.py            # Rich Markdown CLI chatbot
streamlit run program2.py     # Streamlit web chatbot

# Day 4: High-level create_agent
cd ../../day4/code
python program1.py            # Basic create_agent REPL (llama3.2:3b)
python program2.py            # Tool-equipped agent (qwen3.5:0.8b)
```

### Days 5–8: Memory, Middleware, HITL & MySQL Enterprise Agents
```bash
# Day 5: Short-term & SQLite-persisted multi-session memory
cd day5/code
python program1.py            # Stateless REPL
python program2.py            # InMemorySaver (single thread)
python program3.py            # In-memory multi-session (/new, /sessions, /switch)
python program4.py            # Persistent SqliteSaver (memory.db)

# Day 6: HITL, PII redaction & custom middleware
cd ../../day6/code
python program1.py            # HumanInTheLoopMiddleware approval loop
python program2.py            # PIIMiddleware (email & credit_card redaction)
python program3.py            # Custom LoggingMiddleware lifecycle hooks

# Day 7: MySQL Customer Support Agent
cd ../../day7/code
mysql -u root -p < schema.sql
mkdir -p logs
python main.py

# Day 8: Rate-Limited & HITL Customer Support Agent
cd ../../day8/code
mysql -u root -p < schema.sql
mkdir -p logs
python main.py
```

### Days 9–11: LangGraph Workflows & Plan-and-Execute
```bash
# Day 9: Deterministic StateGraph & Mermaid PNG exports
cd day9/code
python program1.py            # Single-node graph -> program1.png
python program2.py            # Sequential pipeline -> program2.png
python program3.py            # Conditional branching -> program3.png

# Day 10: Reducers, cycles, memory & custom ReAct tool graph (writes graphs/programN.png)
cd ../../day10/code
python program3.py            # Cyclic increment loop
python program4.py            # Annotated[list, operator.add] reducer
python program7.py            # Stateful chat graph with InMemorySaver
python program8.py            # Full tool-calling ReAct graph

# Day 11: Plan-and-Execute Travel Planner (Tavily Search)
cd ../../day11/code
python main.py                # Generates image.png & prints Markdown itinerary
```

### Days 12–15: OpenAI Agents SDK, Reflection, Self-Consistency & Routing
```bash
# Day 12: OpenAI Agents SDK playground
cd day12/code/playground
python program1.py            # OpenAI gpt-4o baseline
python program2.py            # Local Ollama via AsyncOpenAI override
python program3.py            # @function_tool calling
python program4.py            # In-memory SQLiteSession
python program5.py            # Persistent SQLiteSession (conversation.db)
python program6.py            # Multi-agent triage -> billing/refund handoffs

# Day 13: Reflection Pattern — GitHub PR Reviewer
cd ../../../day13/code
python main.py

# Day 14: Self-Consistency & Group Chat
cd ../../day14/code/simple && python main.py
cd ../complex && python main.py "Build a TODO REST API"

# Day 15: Routing Pattern — Healthcare Navigator (MySQL)
cd ../../../day15/code
mysql -u root -p < database.sql
python main.py
```

### Days 16–18: Model Context Protocol (MCP)
```bash
# Day 16: Basic MCP Server & stdio client
cd day16/code
python program2.py            # Spawns program1.py via stdio; lists tools/resources/prompts

# Day 17: MCP product catalog & Agent integration
cd ../../day17/code
python program2.py            # Interactive stdio client spawning program1.py
# To run program3.py (Streamable HTTP on :8600/mcp), switch program1.py transport to streamable-http
python program3.py
python program4.py            # MCP server exposing LLM-backed get_joke tool

# Day 18: Secured MCP + FastAPI JWT Auth + mysql_mcp_server
cd ../../day18/code
mysql -u root -p < database.sql
# Terminal 1: FastAPI JWT auth issuer (:8001)
uvicorn backend:app --port 8001 --reload
# Terminal 2: JWT-protected FastMCP server (:8600/mcp)
python mcp_server.py
# Terminal 3: Authenticated OpenAI Agents SDK client
python mcp_client.py
```

### Days 19–20: Agentic RAG, Multimodal PDF RAG & Vector Store CRUD
```bash
# Day 19: ChromaDB Agentic RAG + live watchdog ingestion
cd day19/code
python ingest.py              # Initial ingestion of knowledge-base/
python watcher.py             # (Optional) Watch for file changes
python check_knowledge.py     # Similarity search smoke test
python main.py                # Interactive RAG agent CLI

# Day 20a: Multimodal PDF RAG with Streamlit UI (port 8501)
cd ../../day20/code/rag
python ingest_all.py
streamlit run app.py

# Day 20b: PDF Text & Image Extraction Pipeline
cd ../rag-with-images
python ingest.py

# Day 20c: Metadata-Filtered RAG & Vector Store CRUD
cd ../vector-store-crud
python main.py
```

### Days 21–28: Microsoft Agent Framework & CrewAI Patterns
```bash
# Day 21: Microsoft Agent Framework (Ollama)
cd day21/code
python program1.py            # Basic async chat loop
python program2.py            # Streaming output
python program3.py            # JSON extraction
python program4.py            # Multi-turn session memory
python program5.py            # Single Python function tool
python program6.py            # Multi-tool agent

# Day 23: Magentic / Supervisor Multi-Agent Travel Planner (OpenAI gpt-5 + Tavily)
cd ../../day23/code
python main.py

# Day 24: CrewAI Fundamentals
cd ../../day24/code
python program1.py            # Default LLM single-agent crew
python program2.py            # Local Ollama crewai.LLM
python program3.py            # @tool() decorators & BaseTool

# Day 25: ChromaDB RAG Baseline
cd ../../day25/code
python ingest.py
python retriever.py
python rag.py

# Day 26: RAG Evaluator-Optimizer (CrewAI)
# Choose Pinecone (day26/code) or local ChromaDB (day26/code-chroma)
cd ../../day26/code-chroma
python ingest.py
python test_generator.py
python test_evaluator.py
python test_rag.py

# Day 27: Hierarchical Agents Prototype (direct LLM)
cd ../../day27/code
python main.py

# Day 28: Hierarchical Multi-Agent CrewAI (Process.hierarchical)
cd ../../day28/code
python main.py
```

### Day 29 & Day 30: Event-Driven Agents & Checkpointing
```bash
# Day 29: RabbitMQ Smart Home Event-Driven Agents
cd day29/code
docker compose up -d          # RabbitMQ AMQP (:5672) + Management UI (:15672)
python setup_rabbitmq.py      # Declare home.events exchange & durable queues
# Run each agent in its own terminal:
python brain_agent.py
python actuator_pattern.py
python sensor_agent.py
streamlit run app.py          # Live telemetry dashboard (:8501)

# Day 30: Checkpoint Pattern (LangGraph & OpenAI Agents SDK)
cd ../../Day30/code
python program1.py            # LangGraph InMemorySaver
python program2.py            # LangGraph SqliteSaver (./data/checkpoints.db)
python program3.py            # OpenAI Agents SDK RunState JSON (./data/checkpoint.json)
python program4.py            # OpenAI Agents SDK SQLiteSession (./data/open_ai.db)
```

> **Note:** `day22/` and `day31/` contain conceptual/deployment slide PDFs only (no runnable scripts).

---

## 🛠️ Architecture Highlights

### Sliding-Window Rate Limiting Middleware (`day8/code/middleware.py`)
Intercept requests before hitting the LLM and short-circuit with `jump_to="end"` when quotas are exceeded:
```python
class RateLimitMiddleware(AgentMiddleware):
    def __init__(self):
        super().__init__()
        self.max_requests = MESSAGE_COUNT
        self.duration = MESSAGE_DURATION
        self.timestamps: deque[float] = deque()

    def before_agent(self, state, runtime):
        now = time.time()
        while self.timestamps and self.timestamps[0] < now - self.duration:
            self.timestamps.popleft()
        if len(self.timestamps) >= self.max_requests:
            return {
                "messages": [{
                    "role": "assistant",
                    "content": f"rate limit of {self.max_requests} is hit. Do not answer any question."
                }],
                "jump_to": "end"
            }
        self.timestamps.append(now)
        return None
```

### Structured Intent Routing (`day15/code/router.py`)
Use Pydantic `output_type` schemas on a router agent to dispatch queries to specialized handlers (including deterministic emergency escalation):
```python
class RoutingDecision(BaseModel):
    route: str
    confidence: float
    reason: str

router_agent = Agent(
    name="Router",
    instructions=system_prompt,
    model=MODEL,
    output_type=RoutingDecision
)

def route_user_query(user_query: str):
    result = Runner.run_sync(starting_agent=router_agent, input=user_query)
    return result.final_output
```

### JWT-Protected FastMCP Chained to MySQL MCP Server (`day18/code/mcp_server.py`)
Validate bearer JWTs with scoped `AccessToken` verification, then proxy tool execution to `mysql_mcp_server` over stdio:
```python
class JwtTokenVerifier(TokenVerifier):
    async def verify_token(self, token: str):
        try:
            payload = jwt.decode(token, SECRET, algorithms=[ALGORITHM], audience="mcp_demo")
            return AccessToken(
                token=token,
                client_id="mcp-client",
                subject=payload["sub"],
                scopes=payload["permissions"],
                resource=MCP_URL,
                claims=payload,
            )
        except Exception as e:
            print(f"exception occurred: {e}")
            return None

mcp = FastMCP(
    name="MCP Demo",
    token_verifier=JwtTokenVerifier(),
    auth=AuthSettings(
        issuer_url="http://localhost:8001",
        resource_server_url=MCP_URL,
        required_scopes=["products:read"],
        validate_token_resource=True,
    ),
    json_response=True,
    port=8600,
    host="0.0.0.0",
)
```

### Hierarchical CrewAI Orchestration (`day28/code/crews.py`)
Delegate tasks from a `manager_agent` (CIO) to specialist worker agents using `Process.hierarchical` and structured `InvestmentRecommendation` output:
```python
crew = Crew(
    agents=[equity_analyst_agent, risk_officer_agent],
    manager_agent=chief_invenstment_officer_agent,
    tasks=[fundamental_task, risk_stress_task, executive_memo_task],
    process=Process.hierarchical,
    verbose=VERBOSE
)

result = crew.kickoff(inputs={"ticker": ticker})
final_result = result.tasks_output[-1]
structured_output = getattr(final_result, "pydantic", None)
```

### Event-Driven Base Agent over RabbitMQ (`day29/code/base_agent.py`)
Decouple sensor, reasoning, and actuator agents using a durable topic exchange (`home.events`), persistent messages (`delivery_mode=2`), and manual ACKs:
```python
class BaseAgent:
    def publish(self, routing_key, payload):
        event = {"event_type": routing_key, "source": self.name, "payload": payload}
        self.channel.basic_publish(
            exchange=config.MAIN_EXCHANGE,
            routing_key=routing_key,
            body=json.dumps(event),
            properties=pika.BasicProperties(delivery_mode=2),
        )

    def run(self):
        self.connect()
        self.declare_queue()

        def callback(ch, method, properties, body):
            event = json.loads(body)
            self.handle_event(event)
            ch.basic_ack(delivery_tag=method.delivery_tag)

        self.channel.basic_consume(
            queue=self.queue_name, on_message_callback=callback, auto_ack=False
        )
        self.channel.start_consuming()
```

### Durable JSON Checkpoint Persistence (`Day30/code/program3.py`)
Persist and restore full agent execution state across process restarts with `RunState`:
```python
with open("./data/checkpoint.json", "r") as file:
    data = json.loads(file.read())
    previous_state: RunState = await RunState.from_json(agent, data["state"])

previous_state.add_input(user_input)
response = await Runner.run(agent, previous_state)

state = response.to_state()
with open("./data/checkpoint.json", "w") as file:
    file.write(json.dumps({"state": state.to_json()}))
```

---

## ⚠️ Known Gotchas & Notes

- **`Day30/`** uses a capital `D` on case-sensitive filesystems (Linux/macOS APFS CS).
- **`day26/code/config.py`** spells the Pinecone env vars as `PINCONE_INDEX`, `PINCONE_NAMESPACE`, and `PINCONE_API_KEY`.
- **`day26/code/rag.py`** and **`day26/code-chroma/rag.py`** are leftover Day 25 files; use `test_generator.py`, `test_evaluator.py`, and `test_rag.py` instead.
- **`day27/code/data/db.py`** and **`day28/code/data/db.py`** load `"research_entities.json"` relative to CWD instead of `"data/research_entities.json"`, falling back to default financial values when run from `code/`.
- **`day23/code/app_agents/flights.py`** defines flight tools without passing `tools=[...]` to `Agent(...)`.
- **`day7/code/tools.py`** omits the `@tool` decorator on `find_customer_orders`.
- **`day3/code/program2.py`** resets `messages = []` on Streamlit reruns (not stored in `st.session_state`).
- **`day7` & `day8`** log to `logs/app.log`, so ensure `mkdir -p logs` exists inside `dayN/code/` before running `main.py`.

---

## 📂 Additional Resources

- **[`self_tryout/`](self_tryout/)**: Companion hands-on tryout folder with a `uv`-managed environment ([`pyproject.toml`](self_tryout/pyproject.toml)), [`README.md`](self_tryout/README.md), and [`AGENTS.md`](self_tryout/AGENTS.md) covering Days 1–27.
- **Course Notes & Architecture Diagrams**: Look inside each module's `notes/` subdirectory (e.g., `*.pdf` slide decks and `*.drawio` architecture diagrams).
