# Day 7: Database-Backed Domain Agents & Enterprise Integrations

## Overview
Connects an agent directly to a relational database (MySQL) to serve as a customer support assistant. Demonstrates safe database querying through `@tool` functions with strict business rules (preventing cancellation of shipped or delivered orders).

## File Structure
- `code/schema.sql`: MySQL seed script creating `customers`, `orders`, and `order_items` tables with sample records.
- `code/database.py`: MySQL connection handling, parameterised queries, and CRUD helper functions.
- `code/config.py`: Environment configuration and dual console/file logging setup (`logs/app.log`).
- `code/tools.py`: LangChain `@tool` wrappers (`find_customer`, `find_customer_orders`, `find_order_details`, `cancel_order`).
- `code/agent.py`: `create_customer_support_agent` factory with domain prompt and guardrails.
- `code/main.py`: Rich terminal interactive REPL loop.
- `notes/01-ReAct.pdf`: Theoretical notes on ReAct patterns in database agent systems.

## Key Patterns & Usage
### Business Policy Guardrails inside Tools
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

## Running
```bash
# 1. Initialize schema in MySQL
mysql -u root -p < day7/code/schema.sql

# 2. Run the Customer Support Agent CLI
cd day7/code && python main.py
```

