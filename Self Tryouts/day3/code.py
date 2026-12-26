from langchain.tools import tool
from dotenv import load_dotenv
import os
from langchain.chat_models import init_chat_model,HumanMessage
load_dotenv()

model = os.environ["MODEL"]
model_provider = os.environ["PROVIDER"]

llm = init_chat_model(model=model, model_provider=model_provider)

tools = [get_stock_info, get_weather,tell_me_a_joke]

tools_info = {tool.name : tool for tool in tools}

messages = []
while True:
    query= input(">>")
    if query.lowe() in ['exit','quit']:
        break

    # messages.append({"role":"user","content":query})
    messages.append(HumanMessage(content=query))

    response = llm.invoke(messages=messages)

    if hasattr(response,'tool_calls') and response.tool_calls>0:
        for tool in response.tool_calls:
            print(f"Excuting {tool['name']}")

            tool_function=tools_info[tool['name']]

            result = tool_function.invoke(tool['args'])
            print(f"Tool result : {result}")