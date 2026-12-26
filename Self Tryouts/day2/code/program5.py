from langchain.tools import tool
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os
# Load from ENV File
load_dotenv()
model = os.environ.get("OLLAMA_MODEL", "llama3.2:3b")
provider = os.environ.get("PROVIDER", "ollama")

# create llm connection
llm = init_chat_model(
    # model name
    model=model,
    model_provider=provider
)
@tool
def get_weather(city: str) -> str:
    """
        Description : Get the current weather in a given city.

        Args:
            city (str): The city to get the weather for.

        Returns:
            str: The current weather in the city.
            if the city is not found in dataset, returns a default weather message.
    """
    dataset = {
        "goa": "sunny with a temperature of 25°C",
        "pune": "cloudy with a temperature of 22°C",
        "Mumbai": "rainy with a temperature of 18°C",
    }
    if city in dataset:
        return f"{city}:{dataset[city.lower()]}"
    return f"The current weather in {city} is Cloudy with a temperature of 25°C."


@tool
def get_stock_info(label:str) -> str:
    """
        Description : Get the current stock price of a given label.

        Args:
            label (str): The stock label to get the price for.
        Returns:
            str: The current stock price of the label.
            if the label is not found in dataset, returns a default stock price message.
    """
    data={
        'APPL': '$4T',
        "MSFT": "$2T",
    }

    # get stock info
    if label.upper in data:
        return data[label.upper()]
    else:
        return "No Stock Info Found for the given label"
    
llm = init_chat_model(model=model,model_provider=provider)

llm_with_tools = llm.bind_tools([get_weather,get_stock_info])
# query = input(">")
# query= "What is the weather in goa?"
query= "What is the current stock postion of AAP?"
# query= "What is 40+50?"

# send prompt and get response
response = llm_with_tools.invoke(query)
# response_WO_tool = llm.invoke(query)
# Response validation
if hasattr(response, "tool_calls")and len(response.tool_calls) > 0:
    print("Model is requesting a tool:")
    # model is requesting tool
    print(response.tool_calls)
else:
    print("Model is not requesting any tool:")
    print(response)
# print("-"*50)
# print(response_WO_tool)