from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from dotenv import load_dotenv
import os
load_dotenv()

# Agent/LLM Roles:
# 1. system: used to set the tone/background/persona
# 2. user: used to ask questions or give instructions
# 3. assistant/ai: used to respond to the user and execute tools when necessary
# 4. tool: used to execute tools when necessary
# get the configurations
model = os.environ['MODEL']
model_provider = os.environ['MODEL_PROVIDER']
model = init_chat_model(model, model_provider=model_provider)

system_prompt = """
You are a helpful assistant that can answer questions and execute tools when necessary.
"""

agent = create_agent(model=model,system_prompt=system_prompt)
# get input from user
while True:
    query = input("Enter your question (or type 'exit' to quit): ")
    if query.lower() == 'exit':
        break

    # send the query to the llm
    response = agent.invoke({"messages": [ {"role": "user", "content": query}]})

    # Read the AIMessage (Last Object in list))
    # print the response from the llm
    print(f"AI: {response['messages'][-1].content}")