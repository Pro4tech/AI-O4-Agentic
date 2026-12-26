from langchain_core.tools import BaseTool

# Create a Custom Tool (Same as @tool Decorator)
class GetWeather(BaseTool):
    # Set Metadata
    name :str = "get_weather"
    description:str = "Get the current weather in a given city."

    # override the _run method
    def _run(self, city: str) -> str:
        dataset = {
            "goa": "sunny with a temperature of 25°C",
            "pune": "cloudy with a temperature of 22°C",
            "Mumbai": "rainy with a temperature of 18°C",
        }
        if city in dataset:
            return f"{city}:{dataset[city.lower()]}"
        return f"The current weather in {city} is Cloudy with a temperature of 25°C."
    
get_weather = GetWeather()
print("Weather Tool Loaded")
print(get_weather.invoke(input={"city":"goa"})) # Prints the Tool Metadata