
from tools import get_current_time, get_daily_quote
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage

#create model
model = init_chat_model(model="qwen2.5:3b", model_provider="ollama", temperature=0.3)

# create tools list
tools = [get_current_time, get_daily_quote]

# create agent
system_prompt="""
You are a helpful assistant that can answer questions and execute tools when necessary.
Tools:
- get_current_time: Returns the current time.
- get_daily_quote: Returns a random quote from zenquote.io.
"""

agent = create_agent(model=model, tools=tools, system_prompt=system_prompt)

while True:
    query = input("Enter your question (or type 'exit' to quit): ")
    if query.lower() == 'exit':
        break

    # send the query to the llm
    response = agent.invoke({"messages": [ HumanMessage(content=query)]})

    # Read the AIMessage (Last Object in list))
    # print the response from the llm
    print(f"AI: {response['messages'][-1].content}")