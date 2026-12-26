import day18.config as config
import logging
from router import route_user_query

logger = logging.getLogger(__name__)

while True:
    # get user input
    user_input = input("> ")
    if user_input.lower() in ['exit', 'quit']:
        break

    # check which agent is required to execute the user's query
    result = route_user_query(user_input)
    logger.info(f"result = {result}")
