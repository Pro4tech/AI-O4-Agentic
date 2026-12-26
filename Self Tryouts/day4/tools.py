from langchain.tools import tool
import requests
@tool
def get_current_time()->str:
    """Returns the current time."""
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def get_quote()->str:
    """Returns a random quote."""
    import random
    quotes = [
        "The best way to predict the future is to invent it. - Alan Kay",
        "Life is 10% what happens to us and 90% how we react to it. - Charles R. Swindoll",
        "The only way to do great work is to love what you do. - Steve Jobs",
        "The journey of a thousand miles begins with one step. - Lao Tzu",
        "In the middle of every difficulty lies opportunity. - Albert Einstein"
    ]
    return random.choice(quotes)

@tool
def get_daily_quote()->str:
    """Returns a random quote."""

    response = requests.get('https://zenquotes.io/api/random')

    if response.status_code == 200:
        data = response.json()
        return f"{data[0]['q']} - {data[0]['a']}"
    else:
        return "Could not retrieve quote at this time."