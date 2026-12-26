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

# Input User Prompt
prompt= input(">")

# send the prompt to the model and generate the answer
response = llm.invoke(prompt)

# print the repsonse
print(response.content)