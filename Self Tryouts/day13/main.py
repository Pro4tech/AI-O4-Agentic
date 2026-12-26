from day18.config import BASE_URL, MAX_ITERATIONS
import os
from openai import AsyncOpenAI
from agents import Runner,set_default_openai_client,set_tracing_disabled
from prompts import CRITIC_USER
from tools import fetch_pull_request_diff
from agent_definitions import EvaluationFeedback, reviewer_agent, critic_agent
import logging

from rich.console import Console
from rich.markdown import Markdown

logger = logging.getLogger(__name__)
def validate_env_variables():
    if os.getenv("REVIEWER_MODEL") is None: raise Exception("REVIEWER_MODEL is missing in .env file")
    if os.getenv("CRITIC_MODEL") is None: raise Exception("CRITIC_MODEL is missing in .env file")
    if os.getenv("BASE_URL") is None: raise Exception("BASE_URL is missing in .env file")

# validate if all env variable are properly configured
validate_env_variables()

# create the openai client
ollama_client = AsyncOpenAI(
    base_url=BASE_URL,
    api_key="ollama"
)

# set the default openai client
set_default_openai_client(ollama_client)

# disable tracing
set_tracing_disabled(True)

# create the rich console
console = Console()

while True:
    # get input from user
    user_input = input("enter PR url> ")
    # user_input = "https://github.com/pythoncpp/test-code/pull/1"
    if user_input in ['exit', 'quit']:
        break

    iteration = 0
    while iteration < MAX_ITERATIONS:
        # Format Input
        input_items = [
            {"role":"user","content":f"Fetch and review the pull request at {user_input}"} # HumanMessage
        ]

        # call the review agent
        logger.info(f"[Reviewer] generating the code review")
        review_result = Runner.run_sync(reviewer_agent, input_items)
        # logging.info(review_result)
        console.print(Markdown(review_result.final_output))
        console.print("-" * 80)

        input_items=review_result.to_input_list()


        # Add Intructions for Critic Agent to work on
        critic_input =CRITIC_USER.format(
            diff = "(See the conversation to find the diff)",
            review=review_result.final_output
        )
        # Adding Instrction to input_items
        input_items.append(
            {"role":"user","content":critic_input}
        )
        # call the critic agent
        logger.info(f"[Critic] generating the Critic review")
        critic_result = Runner.run_sync(critic_agent, input_items)
        # logging.info(critic_result)

        # Fetching the Output in EvaluationFeedback type

        result:EvaluationFeedback = critic_result.final_output

        # Check if the critic agent is sufficient
        if result.score =='pass':
            break
        iteration += 1
    
    console.print("----Fina;")
    console.print(Markdown(result.feedback))

