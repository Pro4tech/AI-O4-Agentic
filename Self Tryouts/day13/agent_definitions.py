from agents import Agent
from prompts import CRITIC_SYSTEM, REVIEWER_SYSTEM
from tools import fetch_pull_request_diff
from day18.config import REVIEWER_MODEL, CRITIC_MODEL
from dataclasses import dataclass
from typing import Literal

@dataclass
class EvaluationFeedback:
    """Strucuturued Output from the critic agent"""
    feedback:str
    score: Literal['pass', 'needs_improvement']

# review agent
reviewer_agent = Agent(
    name="Review Agent",
    instructions="",
    tools=[fetch_pull_request_diff],
    model=REVIEWER_MODEL
)

# critic agent
critic_agent = Agent(
    name="Critic Agent",
    instructions="",
    model=CRITIC_MODEL
)
from agents import Agent
from tools import fetch_pull_request_diff
from day18.config import REVIEWER_MODEL,CRITIC_MODEL

# Review Agent
review_agent=Agent(
    name="Review Agent",
    instructions=REVIEWER_SYSTEM,
    tools=[fetch_pull_request_diff],
    model=REVIEWER_MODEL
)

# Critic Agent
critic_agent=Agent(
    name="Critic Agent",
    instructions=CRITIC_SYSTEM,
    tools=[fetch_pull_request_diff],
    model=CRITIC_MODEL,
    output_type=EvaluationFeedback
)