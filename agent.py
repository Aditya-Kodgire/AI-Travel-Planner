from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent

from tools.weather import get_weather
from tools.hotels import get_hotels
from tools.flights import get_flights
from tools.itinerary import create_itinerary

# ======================
# LOAD ENVIRONMENT
# ======================

load_dotenv()

# ======================
# CREATE LLM
# ======================

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

# ======================
# DEFINE TOOLS
# ======================

@tool
def weather_tool(city: str):
    """Get weather information for a city."""
    return str(get_weather(city))


@tool
def hotel_tool(city: str):
    """Get hotel recommendations for a city."""
    return str(get_hotels(city))


@tool
def flight_tool(query: str):
    """
    Get flight information.

    Example:
    Pune to Goa
    """
    return str(get_flights(query))


@tool
def itinerary_tool(query: str):
    """Generate a travel itinerary."""
    return str(create_itinerary(query))


# ======================
# LIST OF TOOLS
# ======================

tools = [
    weather_tool,
    hotel_tool,
    flight_tool,
    itinerary_tool
]

# ======================
# CREATE AGENT
# ======================

agent = create_react_agent(
    model=llm,
    tools=tools
)

# ======================
# TERMINAL TEST MODE
# ======================

if __name__ == "__main__":
    print("🌍 AI Travel Planner")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            break

        try:
            response = agent.invoke(
                {
                    "messages": [
                        ("user", query)
                    ]
                }
            )

            print("\nTravel Agent:")
            print(response["messages"][-1].content)
            print()

        except Exception as e:
            print(f"\nError: {e}\n")