import streamlit as st
from agent import agent

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🌍",
    layout="wide"
)

# ---------------------------
# SIDEBAR
# ---------------------------
st.sidebar.title("🌍 AI Travel Planner")

st.sidebar.info(
    """
    ### Features

    🌤 Weather Forecast

    🏨 Hotel Recommendations

    ✈ Flight Suggestions

    🗓 Personalized Itinerary

    💰 Budget Breakdown
    """
)

# ---------------------------
# TITLE
# ---------------------------
st.title("🌍 AI Travel Planner")
st.caption("Plan your perfect trip with AI")

st.markdown("---")

# ---------------------------
# INPUTS
# ---------------------------
col1, col2 = st.columns(2)

with col1:
    destination = st.text_input(
        "📍 Destination",
        placeholder="Goa"
    )

    days = st.number_input(
        "📅 Number of Days",
        min_value=1,
        value=4
    )

with col2:
    budget = st.number_input(
        "💰 Budget (₹)",
        min_value=1000,
        value=20000
    )

    people = st.number_input(
        "👨‍👩‍👧 Number of Travellers",
        min_value=1,
        value=2
    )

interests = st.multiselect(
    "🎯 Select Interests",
    [
        "🏖 Beaches",
        "🌲 Nature",
        "🍕 Food",
        "🛍 Shopping",
        "🎉 Nightlife",
        "🏔 Adventure"
    ]
)

st.markdown("")

# ---------------------------
# BUTTON
# ---------------------------
if st.button("🚀 Plan My Trip"):

    query = f"""
    Plan a {days}-day trip to {destination}
    for {people} people with a budget of ₹{budget}.

    Interests:
    {', '.join(interests)}

    Include:

    # 🌤 Weather
    Current weather and best time to visit.

    # 🏨 Hotels
    Hotel suggestions with approximate prices.

    # ✈ Flights
    Estimated flight prices and best travel dates.

    # 💰 Budget Breakdown
    Accommodation, food, transport, activities.

    # 🗓 Day-wise Itinerary
    Day 1
    Day 2
    Day 3
    ...

    Use proper markdown headings and bullet points.
    """

    with st.spinner("🧠 AI is planning your trip..."):

        response = agent.invoke(
            {
                "messages": [
                    ("user", query)
                ]
            }
        )

    # ---------------------------
    # EXTRACT TEXT
    # ---------------------------
    answer = response["messages"][-1].content

    if isinstance(answer, list):
        answer = answer[0]["text"]

    st.success("🎉 Your trip plan is ready!")

    st.markdown("---")

    with st.container(border=True):
        st.markdown("## 🌍 Your Personalized Travel Plan")
        st.markdown(answer)

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("---")
st.caption("Made with ❤️ using LangChain, LangGraph and Gemini")