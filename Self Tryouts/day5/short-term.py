from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage

model = init_chat_model(model="qwen2.5:3b", model_provider="ollama", temperature=0.3)
agent=create_agent(
    model=model,
    checkpointer=InMemorySaver(),
)

config = {"configurable":{"thread_id":"Session-1"}}
while True:
    query = input("Enter your question (or type 'exit' to quit): ")
    if query.lower() == 'exit':
        break

    # send the query to the llm
    response = agent.invoke({"messages": [ HumanMessage(content=query)]},config=config)

    # Read the AIMessage (Last Object in list))
    # print the response from the llm
    print(f"AI => {response['messages'][-1].content}")