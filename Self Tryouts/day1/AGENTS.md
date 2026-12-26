# Day 1: LLM Foundations & Multi-Provider Setup

## Overview
Foundational LLM connectivity demonstrating direct prompt-response interaction using `ChatOllama` and provider switching (`ollama` vs `openai`) using environment variables.

## File Structure
- `code/program1.py`: Minimal `ChatOllama` invocation using `llama3.2:3b`.
- `code/program2.py`: Multi-provider CLI REPL reading `PROVIDER` from `.env`.
- `notes/introduction.pdf`: Theoretical notes on LLM foundations.

## Key Patterns & Usage
### 1. Basic Model Invocation
```python
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3.2:3b")
response = llm.invoke("what is the capital of India")
print(response.content)
```

### 2. Provider Switching via Environment
Set `PROVIDER=ollama` or `PROVIDER=openai` (with `OPENAI_API_KEY`) in `.env`:
```python
if provider == 'ollama':
    llm = ChatOllama(model="llama3.2:3b")
elif provider == 'openai':
    llm = ChatOpenAI(model="gpt-4")
```

## Running
```bash
python day1/code/program1.py
python day1/code/program2.py
```

