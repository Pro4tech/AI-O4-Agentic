# Day 8: Production Controls, Rate Limiting & Enterprise HITL

## Overview
Combines database agent operations with production-grade safety mechanisms: sliding-window rate limiting (`RateLimitMiddleware`) that can terminate execution using `jump_to="end"` and multi-action human-in-the-loop approvals for destructive/write tools (`place_order` and `cancel_order`).

## File Structure
- `code/schema.sql`: Database schema expanded with `place_order` support and table definitions.
- `code/database.py`: CRUD operations expanded with `place_order` logic.
- `code/config.py`: Configuration with rate-limiting variables (`MESSAGE_COUNT`, `MESSAGE_DURATION`).
- `code/middleware.py`: Custom sliding-window `RateLimitMiddleware` with queue of timestamps and early exit via `jump_to="end"`.
- `code/tools.py`: Tools for customer lookup, order details, `cancel_order`, and `place_order`.
- `code/agent.py`: Agent equipped with both `RateLimitMiddleware` and `HumanInTheLoopMiddleware`.
- `code/main.py`: Interactive REPL handling both rate-limit notices and interrupt approval decisions.
- `notes/02-HITL.pdf`: Theoretical lecture notes on Human-in-the-Loop governance.

## Key Patterns & Usage
### 1. Sliding-Window Rate Limiting
```python
class RateLimitMiddleware(AgentMiddleware):
    def before_agent(self, state, runtime):
        now = time.time()
        while self.timestamps and self.timestamps[0] < now - self.duration:
            self.timestamps.popleft()
        if len(self.timestamps) >= self.max_requests:
            return {
                "messages": [{"role": "assistant", "content": f"rate limit of {self.max_requests} is hit."}],
                "jump_to": "end"
            }
        self.timestamps.append(now)
        return None
```

### 2. Multi-Action HITL Approval
```python
middleware=[
    RateLimitMiddleware(),
    HumanInTheLoopMiddleware(interrupt_on={'cancel_order': True, 'place_order': True})
]
```

## Running
```bash
# 1. Initialize MySQL database
mysql -u root -p < day8/code/schema.sql

# 2. Run Governed Customer Support Agent
cd day8/code && python main.py
```

