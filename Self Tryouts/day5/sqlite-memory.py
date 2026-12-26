from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage
import sqlite3


DB_FILE="memory.db"

def create_session_table():
    # create connection
    connection = sqlite3.connect(DB_FILE)

    # create a cursor
    cursor = connection.cursor()

    # create table if not exists
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')

    cursor.close()

    connection.commit()
    # close connection
    connection.close()

def create_session_table(session_name:str):
    # create connection
    connection = sqlite3.connect(DB_FILE)

    # create a cursor
    cursor = connection.cursor()

    # create table if not exists
    cursor.execute('''
        insert into sessions (name) values (?)
        )
    ''')

    cursor.close()
    # close connection
    connection.close()

model = init_chat_model(model="qwen2.5:3b", model_provider="ollama", temperature=0.3)
agent=create_agent(
    model=model,
    checkpointer=InMemorySaver(),
)

# create table to store sessions

config = {"configurable":{"thread_id":"Session-1"}}
create_session_table()
create_session_table("Session-1")
while True:
    query = input("Enter your question (or type 'exit' to quit): ")
    if query.lower() == 'exit':
        break

    # send the query to the llm
    response = agent.invoke({"messages": [ HumanMessage(content=query)]},config=config)

    # Read the AIMessage (Last Object in list))
    # print the response from the llm
    print(f"AI => {response['messages'][-1].content}")