from typing import TypedDict

class State(TypedDict):
    # user request
    user_request:str
    
    # agent actual plan
    plan:list[str]

    # current excuting step
    current_step:int

    # excution result after step
    excution_result:list[str]

    # final agent result
    final_result:str