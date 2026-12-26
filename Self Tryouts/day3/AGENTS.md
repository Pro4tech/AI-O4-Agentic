# Day 3: Tool Execution Loops & Interactive Interfaces

## Overview
Constructs explicit tool execution loops (manual ReAct pipelines) that process `tool_calls` by invoking Python tool functions and returning `ToolMessage` payloads back to the LLM. Features CLI output formatted with Rich and an interactive web UI built with Streamlit.

## File Structure
- `tools.py`: Production-grade tool implementations (`get_weather` with OpenWeatherMap, `get_stock_info` with yfinance, `tell_me_a_joke`, `convert_currency`).
- `code.py`: Prototype script for message tracking and model invocation.
- `program1.py`: Full ReAct CLI message loop with Rich markdown rendering.
- `program2.py`: Streamlit-based chatbot interface with session state chat history.

## Key Patterns & Usage
### Manual Tool Execution Loop
```python
llm_with_tools = llm.bind_tools(tools)
response = llm_with_tools.invoke(messages)

if response.tool_calls:
    for call in response.tool_calls:
        tool_fn = tools_by_name[call['name']]
        result = tool_fn.invoke(call['args'])
        messages.append(ToolMessage(content=str(result), tool_call_id=call['id']))
    
    # Model generates final response incorporating tool results
    final_response = llm_with_tools.invoke(messages)
```

## Running
```bash
# Terminal CLI with Rich
python day3/program1.py

# Streamlit Web App
streamlit run day3/program2.py
```

