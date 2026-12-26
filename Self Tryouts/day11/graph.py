from langgraph.graph import StateGraph, START, END
from state import State
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
import os
import logging
from langchain.messages import SystemMessage, HumanMessage
from prompts import planner_system_prompt, planner_user_prompt
from langchain_tavily import TavilySearch
# setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
# loading config from .env file
load_dotenv()

search_tool = TavilySearch(
    max_results=1,
    topic="general")


class State:
    user_request: str
    plan: list[str]
    current_step: int
    excution_result: list[str]
    final_result: str

# loading model with provider
model = os.getenv("MODEL", "qwen2.5:3b")
model_provider = os.getenv("MODEL_PROVIDER", "ollama")

llm = init_chat_model(model=model, model_provider=model_provider)

# Setting Nodes and Graph
def planner_node(state: State):
    logger.info(f"Executing Planner Node: {state}")

    # Sending the user Rqeuest and Get the response
    response = llm.invoke([SystemMessage(content=planner_system_prompt), HumanMessage(content=planner_user_prompt.format(user_request = state["user_request"]))])

    # process the response
    logger.info(response.content)

    steps = []
    for line in response.content.strip().split('\n'):
        line = line.strip()
        if not line:
            continue

        # TODO: Add more robust parsing logic here to handle different formats of steps(like 1., 2., 3. or - , * etc from the line.)

        steps.append(line)
    logger.info(f"Parsed Steps: {steps}")

    return {
        "plan": steps,
        "current_step": 0,
        "excution_result": [],
        "final_result": ""
    }

def executor_node(state: State):

    # get the state memebers
    step_index = state['current_step']
    step = state['plan'][step_index]
    total_steps = len(state['plan'])

    logger.info(f"Excuting Executor Node Job for step:{step_index}")
    logger.info(f"excuting step : {step}")

    response = llm.invoke ([
        SystemMessage(content = """
                      Convert the current step onto a valid web search query.
                        Return the search query ONLY. Nothing else
                      """),
        HumanMessage(content =step)
    ])
    query = response.content.strip()
    logger.info(f"Search Query: {query}")

    # Search on Internet for Real-Time Result
    # Implement Tavily Search tool
    result = search_tool.invoke(query)

    # parse result and get the first result
    parts=[]
    for r in result['results']:
        title = parts.append(r['title'])
        content = parts.append(r['content'])
        parts.append(f"Title: {title}, Content: {content}")

    logger.info("Summarize Result")

    excutor_response = llm.invoke ([
        SystemMessage(content = ),
        HumanMessage(content =)
    ])

    return {
        "excution_result": excutor_response,
        "current_step":step_index +1
    }


def router_node(state: State):
    # decide whether to generate the final result
    # or continue calling executor to execute the next step
    if state["current_step"] >= len(state["plan"]):
        return "executor"
    return "final"

def final_node(state: State):
    logger.info("Generating the final result")

    result = llm.invoke([
        SystemMessage(content="final_system_prompt"),
        HumanMessage(content="final_user_prompt".format(user_request = state["user_request"])),
        plan = "\n".join(state['plan']),
        results = state['execution_result']
    ])



def create_graph():
    ## Create Graph
    graph = StateGraph(State)

    ## Adding Nodes
    graph.add_node("planner",planner_node)
    graph.add_node("executor",executor_node)
    graph.add_node("final",final_node)

    ## Adding edges
    graph.add_edge(START, "planner")
    graph.add_edge("planner", "executor")
    graph.add_conditional_edges("executor", {"final": lambda state: state["current_step"] >= len(state["plan"])})
    graph.add_edge("final", END)

    ## compile the graph
    app=graph.compile()

    # Create a image represntation
    image = app.get_graph().draw_mermaid_png()
    with open("main-1.png", "wb") as file:
        file.write(image)

    return app


