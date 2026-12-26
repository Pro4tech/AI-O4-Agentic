# Day 2: Tools & Function Calling Foundations

## Overview
Introduces tools and function calling. Explores model abstraction via `init_chat_model()`, defining custom tools using both the `@tool` decorator and `BaseTool` subclassing, and tool binding using `bind_tools()`.

## File Structure
- `code/program1.py`: Dynamic model loading via `init_chat_model(model, model_provider)` with `.env`.
- `code/program2.py`: CLI interaction using `ChatOllama`.
- `code/program3.py`: Defining custom tools using the `@tool` decorator with full schema docstrings.
- `code/program4.py`: Defining custom tools by subclassing `BaseTool` and implementing `_run()`.
- `code/program5.py`: Binding tools to LLM via `llm.bind_tools([get_weather])` and parsing model `tool_calls`.

## Key Patterns & Usage
### 1. Functional Tool Docstrings
```python
from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """
    Description : Get the current weather in a given city.
    Args:
        city (str): The city to get the weather for.
    Returns:
        str: Current weather status.
    """
    return f"{city}: Sunny, 25°C"
```

### 2. Tool Binding & Call Inspection
```python
llm_with_tools = llm.bind_tools([get_weather])
response = llm_with_tools.invoke("What is the weather in Pune?")
# Model outputs tool_calls if a tool invocation is warranted:
if response.tool_calls:
    print(response.tool_calls)
```

## Running
```bash
python day2/code/program1.py
python day2/code/program3.py
python day2/code/program4.py
python day2/code/program5.py
```

