from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)


def create_itinerary(query):
    prompt = f"""
    Create a detailed travel itinerary.

    User request:
    {query}

    Include:
    - Day-wise plan
    - Estimated expenses
    - Food recommendations
    - Activities
    """

    response = llm.invoke(prompt)

    return response.content