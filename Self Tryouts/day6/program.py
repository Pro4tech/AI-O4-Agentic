from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from langchain.agents.middleware import HumanInTheLoopMiddleware

@tool
def get_weather(city: str) -> str:
    """Get the weather for a given location."""
    # In a real implementation, you would call a weather API here.
    data = {
        "pune": "The weather in Pune is sunny with a high of 30°C.",
        "mumbai": "The weather in Mumbai is cloudy with a high of 28°C.",
    }
    return data[city.lower()] if city.lower() in data else "Weather data not available for this location."

@tool
def send_email(sender:str, subject:str, body:str) -> None:
    """
    Description : Send an email.
    
    Agruments:
    - sender : The email address of the sender.
    - subject : The subject of the email.
    - body : The body of the email.

    Returns: None
    """
    # In a real implementation, you would send an email here.
    return f"Email sent from {sender} with subject '{subject}' and body '{body}'."

@tool
def edit_file(path:str) -> str:
    """
    Description : Edit a file.
    
    Agruments:
    - path : The path of the file to be edited.

    Returns: str
    """
    # In a real implementation, you would edit the file here.
    return f"File at {path} has been edited."

# Create model
model = init_chat_model(model="qwen2.5:3b", model_provider="ollama")

config = {"configurable":{"thread_id":"Session-1"}}
# Create an agent
agent = create_agent(
    model=model, 
    tools=[get_weather, send_email, edit_file],
    system_prompt=" You are a helpful assistant that can provide weather information, send emails, and edit files.",
    checkpointer=InMemorySaver(),
    middleware=[HumanInTheLoopMiddleware(interrupt_on={"edit_file":True})],
)

while True:
    query = input("> ")
    if query in ['exit', 'quit']:
        break

    # send the query to the agent
    response = agent.invoke({
        "messages": [HumanMessage(content=query)]
    },config=config)

    print(response)
    # check if any interrupt is triggered by the agent
    if '__interrupt__' in response:

        # get interrupt object
        interrupt = response['__interrupt__'][0]

        # check if the interrupt is for the edit_file tool
        tool = interrupt.value['action_requests'][0]

        # print the approval message
        print(tool['description'])

        decision = input("Approve : (yes/no) ? ")

        if decision.strip().lower() == 'y':
            decision = {'type':'approve'}
        else:
            decision = {'type':'reject', 'message':'User rejected the tool action.'}

        # send user confirmation to the agent

        response=agent.invoke(Command(resume={'decisions': [decision]}),config=config)
    
    
    # print response
    print(response['messages'][-1].content)