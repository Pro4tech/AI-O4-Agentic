# Using OPENAI_AGENTS_SDK with OPENAI_API_KEY
from agents import Agent, Runner
from dotenv import load_dotenv

load_dotenv()
agent=Agent(
    name="assistant",
    instructions = "you are a helpful agent",
    model="gpt-4o"
)

while True:
    user_input = input(">")
    if user_input in ['exit','quit']:
        break

    response = Runner.run_sync(
        starting_agent=agent,
        input=user_input
    )

    print(f"[agent]>{response.final_output}")
    print()