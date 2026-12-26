from langchain_ollama import ChatOllama

# create an instance of ChatOllama
llm = ChatOllama(
    # model name
    model="llama3.2:3b"
)

# Input User Prompt
prompt= input(">")

# send the prompt to the model and generate the answer
response = llm.invoke(prompt)

# print the repsonse
print(response.content)