# Day 6: Human-in-the-Loop (HITL), Guardrails & Custom Middleware

## Overview
Introduces production controls: pausing execution for human approval before dangerous tools execute (`HumanInTheLoopMiddleware`), redacting sensitive PII (`PIIMiddleware`), and intercepting agent lifecycle events via custom `AgentMiddleware` subclasses.

## File Structure
- `program.py`: HITL approval workflow with `HumanInTheLoopMiddleware(interrupt_on={"edit_file": True})`.
- `program1.py`: Multi-tool HITL agent interrupting on both `delete_file` and `send_email`.
- `program2.py`: Privacy guardrail using `PIIMiddleware` to redact email addresses and credit cards on input/output.
- `program3.py`: Custom `AgentMiddleware` (`LoggingMiddleware`) overriding `before_agent`, `after_agent`, `before_model`, and `after_model`.

## Key Patterns & Usage
### 1. Human-in-the-Loop Interrupt & Resume
```python
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.types import Command

agent = create_agent(
    model=model,
    tools=[delete_file],
    middleware=[HumanInTheLoopMiddleware(interrupt_on={"delete_file": True})],
    checkpointer=InMemorySaver()
)

response = agent.invoke({"messages": [HumanMessage(content="Delete file /tmp/log.txt")]}, config=config)

if "__interrupt__" in response:
    # User decision: 'approve' or 'reject'
    decision = {"type": "approve"}
    result = agent.invoke(Command(resume={"decisions": [decision]}), config=config)
```

### 2. PII Redaction Guardrail
```python
from langchain.agents.middleware import PIIMiddleware

middleware = [
    PIIMiddleware("email", strategy="redact", apply_to_input=True, apply_to_output=True),
    PIIMiddleware("credit_card", strategy="redact", apply_to_input=True, apply_to_output=True)
]
```

## Running
```bash
# HITL tool confirmation
python day6/program.py
python day6/program1.py

# PII redaction test
python day6/program2.py

# Custom lifecycle middleware
python day6/program3.py
```

