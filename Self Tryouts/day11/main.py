import logging
from graph import create_graph

# setup Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

app = create_graph()

# Create a image represntation
image = app.get_graph().draw_mermaid_png()
with open("main-1.png", "wb") as file:
    file.write(image)

while True:
    # Plan a family trip to Pune for 3 Days from 17 November to 19 November for 2 Adults and 1 Child. The budget is 50k INR.
    # user_input = input("Enter your request (or type 'exit' to quit): ")
    user_input = "Plan a family trip to Pune for 3 Days from 17 November to 19 November for 2 Adults and 1 Child. The budget is 50k INR."
    if user_input in ["exit", "quit"]:
        break
    response = app.invoke({"user_request": user_input})
    print(response)