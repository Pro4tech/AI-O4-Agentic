# OpenAI with Permament Memory Implementation using sqlite
from agents import Agent, Runner, set_default_openai_client, set_tracing_disabled, function_tool, SQLiteSession
from openai import AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()
# # create a ollama client
# ollama_client = AsyncOpenAI(
#     base_url="http://localhost:11434/v1",
#     api_key="ollama"
# )

# # set the default OpenAI client
# set_default_openai_client(ollama_client)

# # disable the tracing 
# set_tracing_disabled(True)

# Create Session memeory
session_memory = SQLiteSession("session-1")
# select the model
MODEL = "gpt-4o"

# create multiple agents

# billing agent to handle all billing related queries
billing_agent = Agent(
    name="Billing agent",
    instructions="you are a billing agent expert in handling all the billing related queries",
    model=MODEL
)

# refund agent to handle all refund related queries
refund_agent = Agent(
    name="Refund agent",
    instructions="you are a refund agent expert in handling all refund related queries",
    model=MODEL
)

# triage agebt
triage_agent = Agent(
    name = 'Triage agent',
    instructions = """
    you are the first point of contact in the application
    your job is to router the query/questions to one of the agents
    - Billing agent: use this agent if the query/questions is related to billing
    - Refund agent: use this agent if the query/questions is related to refunds
    """,
    model=MODEL,
    handoffs=[billing_agent,refund_agent] # Needed to transfer one agent to another agent
)

while True:
    # Get the User Inputsession_memory
    user_input = input("[User]>")
    if user_input in ['exit','quit']:
        break


    response = Runner.run_sync(
        starting_agent=triage_agent,
        input=user_input,
        session=session_memory
    )

    # finding the agent to asak the query
    print(f"[{response.last_agent.name}]>{response.final_output}")
