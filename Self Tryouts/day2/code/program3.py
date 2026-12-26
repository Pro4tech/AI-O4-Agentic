from langchain.tools import tool

@tool
def get_weather(city: str) -> str:
    """
        Description : Get the current weather in a given city.

        Args:
            city (str): The city to get the weather for.

        Returns:
            str: The current weather in the city.
            if the city is not found in dataset, returns a default weather message.
    """
    dataset = {
        "goa": "sunny with a temperature of 25°C",
        "pune": "cloudy with a temperature of 22°C",
        "Mumbai": "rainy with a temperature of 18°C",
    }
    if city in dataset:
        return f"{city}:{dataset[city.lower()]}"
    return f"The current weather in {city} is Cloudy with a temperature of 25°C."

print("Weather Tool Loaded")

print(get_weather) # Prints the Tool Metadata

# Tool Invocation
# print(get_weather.invoke("goa"))
print(get_weather.invoke({"city": "panaji"}))