import streamlit as st
from agent import agent

st.title("🌍 AI Travel Planner")

destination = st.text_input("Destination")
days = st.number_input("Number of Days", min_value=1, value=3)
budget = st.number_input("Budget (₹)", min_value=1000, value=10000)
people = st.number_input("Number of Travellers", min_value=1, value=2)

interests = st.multiselect(
    "Interests",
    [
        "Beaches",
        "Adventure",
        "Nightlife",
        "Nature",
        "Food",
        "Shopping"
    ]
)

if st.button("Plan My Trip"):

    query = f"""
    Plan a {days}-day trip to {destination}
    for {people} people with a budget of ₹{budget}.

    Interests:
    {', '.join(interests)}

    Include:
    - Weather
    - Hotel suggestions
    - Flight suggestions
    - Day-wise itinerary
    - Estimated expenses
    """

    with st.spinner("Planning your trip..."):
        response = agent.invoke(
            {
                "messages": [
                    ("user", query)
                ]
            }
        )

    st.subheader("Your Travel Plan")
    st.write(response["messages"][-1].content)