import asyncio
import math
from datetime import date, timedelta

import streamlit as st
from autogen_agentchat.agents import AssistantAgent

from agents import (
    create_model_client,
    create_flight_agent,
    create_attraction_agent
)

from database import (
    search_flights,
    search_hotels,
    search_attractions
)

from tools import (
    book_flight_tool,
    confirm_booking_tool
)


# =========================================
# 1. PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="TripMate | Travel Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================
# 2. CLEAN, HIGH-CONTRAST THEME
# =========================================

st.markdown("""
<style>

/* Main page */
.stApp {
    background-color: #FFFFFF;
    color: #172033;
}

[data-testid="stHeader"] {
    background-color: #FFFFFF !important;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* All normal text */
p, li, label, span, strong, b, div[data-testid="stMarkdownContainer"] {
    color: #263449;
}

/* Headings */
h1, h2, h3, h4 {
    color: #14213D !important;
    font-weight: 700 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #F1F5F9;
    border-right: 1px solid #D8E0EA;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #14213D !important;
}

/* Form container in sidebar */
[data-testid="stForm"] {
    border: 1px solid #D8E0EA !important;
    background-color: #F8FAFC !important;
}

/* Input fields (text, number, date) */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
div[data-baseweb="input"],
div[data-baseweb="base-input"] {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
    border-color: #AAB7C8 !important;
    border-radius: 7px !important;
}

.stTextInput input::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
}

/* Number input + / - buttons */
.stNumberInput button {
    background-color: #E2E8F0 !important;
    color: #172033 !important;
    border: none !important;
}

.stNumberInput button svg {
    fill: #172033 !important;
}

/* Select boxes */
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #AAB7C8 !important;
}

div[data-baseweb="select"] *,
div[data-baseweb="select"] span {
    color: #172033 !important;
    -webkit-text-fill-color: #172033 !important;
}

div[data-baseweb="select"] svg {
    fill: #172033 !important;
}

/* Dropdown lists and calendar popups */
div[data-baseweb="popover"],
div[data-baseweb="popover"] > div,
div[data-baseweb="popover"] ul,
div[data-baseweb="menu"],
div[data-baseweb="calendar"] {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

div[data-baseweb="popover"] li,
div[data-baseweb="popover"] li *,
div[data-baseweb="calendar"] *,
div[data-baseweb="popover"] [role="option"],
div[data-baseweb="popover"] [role="option"] * {
    background-color: #FFFFFF !important;
    color: #172033 !important;
}

div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] [role="option"]:hover,
div[data-baseweb="popover"] [aria-selected="true"] {
    background-color: #DBEAFE !important;
}

/* Date input icon */
.stDateInput svg {
    fill: #172033 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
    border: 1px solid #1D4ED8 !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
}

.stButton button *,
.stFormSubmitButton button * {
    color: #FFFFFF !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #1E40AF !important;
    border-color: #1E40AF !important;
}

/* Disabled buttons */
.stButton button:disabled {
    background-color: #CBD5E1 !important;
    color: #475569 !important;
    border-color: #CBD5E1 !important;
}

.stButton button:disabled * {
    color: #475569 !important;
}

/* Checkbox */
[data-testid="stCheckbox"] label,
[data-testid="stCheckbox"] label * {
    color: #172033 !important;
}

[data-testid="stCheckbox"] span[data-baseweb="checkbox"] > span,
[data-baseweb="checkbox"] > div:first-child {
    background-color: #FFFFFF !important;
    border: 2px solid #64748B !important;
}

/* Tabs */
button[data-baseweb="tab"],
button[data-baseweb="tab"] * {
    color: #263449 !important;
    font-weight: 700 !important;
}

button[data-baseweb="tab"][aria-selected="true"],
button[data-baseweb="tab"][aria-selected="true"] * {
    color: #1D4ED8 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    border-bottom-color: #1D4ED8 !important;
}

/* Expander */
[data-testid="stExpander"],
[data-testid="stExpander"] details {
    background-color: #F8FAFC !important;
    border: 1px solid #D7E0EA !important;
    border-radius: 8px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary *,
[data-testid="stExpander"] details * {
    color: #172033 !important;
    background-color: transparent !important;
}

[data-testid="stExpander"] svg {
    fill: #172033 !important;
}

/* Alerts: st.info / st.warning / st.success / st.error */
[data-testid="stAlert"],
[data-testid="stAlertContainer"] {
    background-color: #EFF6FF !important;
    border: 1px solid #BFDBFE !important;
    border-radius: 9px !important;
}

[data-testid="stAlert"] *,
[data-testid="stAlertContainer"] * {
    color: #172033 !important;
    background-color: transparent !important;
}

[data-testid="stAlert"] hr,
[data-testid="stAlertContainer"] hr {
    border-color: #94A3B8 !important;
}

/* Metrics */
[data-testid="stMetric"],
[data-testid="stMetric"] * {
    color: #172033 !important;
}

/* Code blocks (booking results) */
[data-testid="stCode"],
[data-testid="stCode"] pre,
[data-testid="stCode"] code,
[data-testid="stCode"] code * {
    background-color: #F1F5F9 !important;
    color: #172033 !important;
}

/* Cards */
.trip-card {
    background-color: #F8FAFC;
    border: 1px solid #D7E0EA;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 14px;
    color: #172033;
}

.trip-card h3 {
    color: #14213D !important;
    margin-top: 0;
}

.trip-card p,
.trip-card b {
    color: #334155 !important;
}

/* Hero */
.hero {
    background-color: #EFF6FF;
    border: 1px solid #BFDBFE;
    border-radius: 14px;
    padding: 25px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #173B75 !important;
    margin-bottom: 5px;
}

.hero p {
    color: #334155 !important;
    margin-bottom: 0;
}

/* Captions */
[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] p {
    color: #526174 !important;
}

/* Dividers */
hr {
    border-color: #D8E0EA !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748B !important;
    font-size: 13px;
    padding: 15px;
}

.footer b {
    color: #475569 !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# 3. HELPER FUNCTIONS
# =========================================

def money(value):
    return f"₹{float(value):,.2f}"


def get_message(response, agent_name):

    for message in reversed(response.messages):
        if message.source == agent_name:
            return str(message.content)

    return "No recommendation was generated."


def flight_to_text(flights):

    return "\n".join(
        f"""
        Airline: {flight['airline']}
        Flight: {flight['flight_number']}
        From: {flight['source_city']}
        To: {flight['destination_city']}
        Departure: {flight['departure_time']}
        Arrival: {flight['arrival_time']}
        Price: Rs. {flight['price']}
        Available seats: {flight['available_seats']}
        """
        for flight in flights
    )


def hotel_to_text(hotels):

    return "\n".join(
        f"""
        Hotel: {hotel['hotel_name']}
        City: {hotel['city']}
        Price per night: Rs. {hotel['price_per_night']}
        Rating: {hotel['rating']}
        Available rooms: {hotel['available_rooms']}
        """
        for hotel in hotels
    )


def attraction_to_text(attractions):

    return "\n".join(
        f"""
        Attraction: {item['attraction_name']}
        Description: {item['description']}
        Entry fee: Rs. {item['entry_fee']}
        Duration: {item['duration_hours']} hours
        """
        for item in attractions
    )


def get_default_recommendations(
    flights,
    hotels,
    attractions,
    destination
):

    flight_text = "No suitable flights found."
    hotel_text = "No suitable hotels found."
    attraction_text = "No attractions found."

    if flights:
        best = min(
            flights,
            key=lambda item: float(item["price"])
        )

        flight_text = (
            f"Lowest-priced flight: {best['airline']} "
            f"({best['flight_number']}) at "
            f"{money(best['price'])} per passenger."
        )

    if hotels:
        best = max(
            hotels,
            key=lambda item: (
                float(item["rating"] or 0),
                -float(item["price_per_night"])
            )
        )

        hotel_text = (
            f"Recommended hotel: {best['hotel_name']}, "
            f"rated {best['rating']}/5, at "
            f"{money(best['price_per_night'])} per room per night."
        )

    if attractions:
        attraction_text = (
            f"{len(attractions)} attractions are available "
            f"in {destination}. Review their entry fees "
            f"and visit durations before planning."
        )

    return flight_text, hotel_text, attraction_text


# =========================================
# 4. AI RECOMMENDATION WORKFLOW
# =========================================

async def generate_recommendations(
    flights,
    hotels,
    attractions,
    source,
    destination,
    flight_budget,
    hotel_budget
):

    recommendations = get_default_recommendations(
        flights,
        hotels,
        attractions,
        destination
    )

    flight_recommendation = recommendations[0]
    hotel_recommendation = recommendations[1]
    attraction_recommendation = recommendations[2]

    model_client = None

    try:

        model_client = create_model_client()

        # FLIGHT AGENT

        if flights:

            agent = create_flight_agent(model_client)

            response = await agent.run(
                task=f"""
                Analyse these verified flight records.

                Route: {source} to {destination}
                Budget per passenger: Rs. {flight_budget}

                {flight_to_text(flights)}

                Compare fare, timings and seat availability.
                Recommend the most suitable flight.

                Use only the supplied database information.
                Do not invent details.
                """
            )

            flight_recommendation = get_message(
                response,
                "FlightAgent"
            )

        # HOTEL ADVISOR

        if hotels:

            agent = AssistantAgent(
                name="HotelAdvisor",
                model_client=model_client,
                system_message="""
                You are a hotel recommendation agent.

                Compare hotels based on price, ratings,
                and room availability.

                Recommend the best value-for-money hotel.
                Use only supplied information.
                Do not invent prices or ratings.
                """
            )

            response = await agent.run(
                task=f"""
                Destination: {destination}
                Maximum budget per room per night: Rs. {hotel_budget}

                {hotel_to_text(hotels)}

                Recommend the best value-for-money hotel.
                Explain your choice.
                """
            )

            hotel_recommendation = get_message(
                response,
                "HotelAdvisor"
            )

        # ATTRACTION AGENT

        if attractions:

            agent = create_attraction_agent(model_client)

            response = await agent.run(
                task=f"""
                Destination: {destination}

                {attraction_to_text(attractions)}

                Recommend attractions.
                Compare entry fees and visit durations.
                Suggest a sightseeing order.

                These are recommendations only.
                No attraction tickets are being booked.

                Use only supplied information.
                """
            )

            attraction_recommendation = get_message(
                response,
                "AttractionAgent"
            )

    except Exception as error:

        print("AI recommendation error:", repr(error))
        print("Using database-based recommendations.")

    finally:

        if model_client is not None:
            await model_client.close()

    return (
        flight_recommendation,
        hotel_recommendation,
        attraction_recommendation
    )


# =========================================
# 5. SIDEBAR - TRIP DETAILS
# =========================================

with st.sidebar:

    st.title("✈️ TripMate")
    st.caption("AI-powered Multi-Agent Travel Planner")

    st.divider()

    st.subheader("Plan Your Trip")

    # Group size is outside the form so that
    # the number of name fields updates immediately.

    group_size = st.selectbox(
        "Number of travellers",
        [1, 2, 3, 4, 5],
        index=0,
        key="group_size"
    )

    with st.form("trip_search_form"):

        source = st.text_input(
            "Departure city",
            value="Delhi"
        )

        destination = st.selectbox(
            "Destination",
            ["Jaipur", "Goa", "Manali", "Mumbai"]
        )

        flight_budget = st.number_input(
            "Flight budget per person (₹)",
            min_value=500,
            max_value=200000,
            value=10000,
            step=500
        )

        hotel_budget = st.number_input(
            "Hotel budget per room per night (₹)",
            min_value=500,
            max_value=100000,
            value=3000,
            step=500
        )

        check_in = st.date_input(
            "Hotel check-in",
            value=date.today() + timedelta(days=7),
            min_value=date.today()
        )

        check_out = st.date_input(
            "Hotel check-out",
            value=date.today() + timedelta(days=9),
            min_value=date.today() + timedelta(days=1)
        )

        st.divider()

        st.markdown("### Traveller Details")

        passenger_names = []

        for index in range(group_size):

            passenger_name = st.text_input(
                f"Traveller {index + 1} full name",
                placeholder=f"Enter traveller {index + 1} name",
                key=f"traveller_name_{index}"
            )

            passenger_names.append(passenger_name.strip())

        search_button = st.form_submit_button(
            "🔍 Search My Trip",
            use_container_width=True
        )

    st.divider()

    st.caption(
        "Demo application | Simulated bookings only"
    )


# =========================================
# 6. SEARCH WORKFLOW
# =========================================

if search_button:

    if not source.strip():

        st.error("Please enter a departure city.")

    elif check_out <= check_in:

        st.error("Check-out must be after check-in.")

    elif any(not name for name in passenger_names):

        st.error("Please enter the name of every traveller.")

    elif len(set(name.lower() for name in passenger_names)) != len(passenger_names):

        st.error("Please enter a separate name for every traveller.")

    else:

        with st.spinner(
            "Searching flights, hotels and attractions..."
        ):

            try:

                # FLIGHTS

                flights = search_flights(
                    source_city=source.strip(),
                    destination_city=destination,
                    max_price=flight_budget
                )

                # Hotels: filter by budget and available rooms.
                # A group of 1-3 needs 1 room.
                # A group of 4-5 needs 2 rooms.

                required_rooms = math.ceil(group_size / 3)

                hotels = search_hotels(destination)

                hotels = [
                    hotel for hotel in hotels
                    if float(hotel["price_per_night"]) <= hotel_budget
                    and hotel["available_rooms"] >= required_rooms
                ]

                # ATTRACTIONS

                attractions = search_attractions(destination)

                # SAVE SEARCH RESULTS

                st.session_state["flight_options"] = flights
                st.session_state["hotel_options"] = hotels
                st.session_state["attraction_options"] = attractions

                st.session_state["search_source"] = source.strip()
                st.session_state["search_destination"] = destination

                st.session_state["search_check_in"] = check_in
                st.session_state["search_check_out"] = check_out

                st.session_state["search_passengers"] = passenger_names
                st.session_state["search_group_size"] = group_size

                st.session_state["search_flight_budget"] = flight_budget
                st.session_state["search_hotel_budget"] = hotel_budget

                st.session_state["required_rooms"] = required_rooms

                # CLEAR OLD BOOKING RESULTS

                for key in [
                    "flight_booking_result",
                    "hotel_booking_result"
                ]:
                    st.session_state.pop(key, None)

                # AI RECOMMENDATIONS

                recommendations = asyncio.run(
                    generate_recommendations(
                        flights,
                        hotels,
                        attractions,
                        source.strip(),
                        destination,
                        flight_budget,
                        hotel_budget
                    )
                )

                st.session_state["flight_recommendation"] = recommendations[0]
                st.session_state["hotel_recommendation"] = recommendations[1]
                st.session_state["attraction_recommendation"] = recommendations[2]

                st.session_state["trip_searched"] = True

            except Exception as error:

                st.error(f"Trip search error: {error}")


# =========================================
# 7. HERO SECTION
# =========================================

st.markdown(
    """
    <div class="hero">
        <h1>Discover. Compare. Travel.</h1>
        <p>
            Plan your group journey with intelligent AI agents.
            Compare flights, choose hotels and explore destinations.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================
# 8. WELCOME SCREEN
# =========================================

if not st.session_state.get("trip_searched", False):

    st.header("Your journey starts here")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="trip-card">
                <h3>✈️ Flights</h3>
                <p>Search and compare flights.
                Book tickets for up to five travellers.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="trip-card">
                <h3>🏨 Hotels</h3>
                <p>Compare hotel prices and ratings.
                Maximum three guests per room.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="trip-card">
                <h3>📍 Explore</h3>
                <p>Discover tourist attractions,
                entry fees and sightseeing suggestions.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.info(
        "Choose your group size and enter traveller names in the sidebar. "
        "Then select your destination and click Search My Trip."
    )


# =========================================
# 9. MAIN TRIP DASHBOARD
# =========================================

if st.session_state.get("trip_searched", False):

    flights = st.session_state["flight_options"]
    hotels = st.session_state["hotel_options"]
    attractions = st.session_state["attraction_options"]

    source = st.session_state["search_source"]
    destination = st.session_state["search_destination"]

    check_in = st.session_state["search_check_in"]
    check_out = st.session_state["search_check_out"]

    passenger_names = st.session_state["search_passengers"]
    group_size = st.session_state["search_group_size"]
    required_rooms = st.session_state["required_rooms"]

    nights = (check_out - check_in).days

    st.header("Your Trip Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Departure", source)
    col2.metric("Destination", destination)
    col3.metric("Travellers", group_size)
    col4.metric("Rooms required", required_rooms)

    st.caption(
        f"Hotel stay: {check_in:%d %b %Y} to "
        f"{check_out:%d %b %Y} ({nights} nights)"
    )

    with st.expander("View traveller names"):
        for index, name in enumerate(passenger_names, start=1):
            st.write(f"{index}. {name}")

    st.divider()

    # =====================================
    # 10. TABS
    # =====================================

    flight_tab, hotel_tab, attraction_tab, summary_tab = st.tabs(
        [
            "✈️ Flights",
            "🏨 Hotels",
            "📍 Explore",
            "🧳 Trip Summary"
        ]
    )

    # =====================================
    # 11. FLIGHTS
    # =====================================

    with flight_tab:

        st.header("Available Flights")

        st.caption(
            "Flight fares are calculated per passenger."
        )

        st.info(
            "Schedules and fares are sample database data, "
            "not live airline availability."
        )

        if not flights:

            st.warning(
                f"No flights found from {source} to {destination} "
                "within your selected per-person budget."
            )

        else:

            st.info(
                st.session_state["flight_recommendation"]
            )

            flight_ids = [
                flight["flight_id"]
                for flight in flights
            ]

            selected_flight_id = st.selectbox(
                "Select your preferred flight",
                flight_ids,
                format_func=lambda flight_id: next(
                    (
                        f"{flight['airline']} | "
                        f"{flight['flight_number']} | "
                        f"{money(flight['price'])} per person"
                        for flight in flights
                        if flight["flight_id"] == flight_id
                    ),
                    str(flight_id)
                ),
                key="selected_flight_id"
            )

            selected_flight = next(
                flight for flight in flights
                if flight["flight_id"] == selected_flight_id
            )

            st.markdown(
                f"""
                <div class="trip-card">
                    <h3>✈️ {selected_flight['airline']}</h3>
                    <p><b>Flight:</b> {selected_flight['flight_number']}</p>
                    <p><b>Route:</b> {selected_flight['source_city']}
                    → {selected_flight['destination_city']}</p>
                    <p><b>Departure:</b> {selected_flight['departure_time']}</p>
                    <p><b>Arrival:</b> {selected_flight['arrival_time']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

            total_flight_cost = (
                float(selected_flight["price"]) * group_size
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Price per person",
                money(selected_flight["price"])
            )

            col2.metric(
                "Available seats",
                selected_flight["available_seats"]
            )

            col3.metric(
                "Group flight total",
                money(total_flight_cost)
            )

            st.divider()

            st.subheader("Flight Booking Review")

            st.write(f"**Number of travellers:** {group_size}")

            for index, name in enumerate(passenger_names, start=1):
                st.write(f"{index}. {name}")

            if selected_flight["available_seats"] < group_size:

                st.error(
                    "This flight does not have enough seats "
                    "for your entire group."
                )

            st.warning(
                "This is a simulated flight booking. "
                "No real airline tickets or payments will be issued."
            )

            flight_approval = st.checkbox(
                "I have reviewed the flight and passenger details "
                "and approve this group booking.",
                key="flight_booking_approval"
            )

            if st.button(
                "✅ Confirm Group Flight Booking",
                use_container_width=True,
                disabled=(
                    not flight_approval
                    or selected_flight["available_seats"] < group_size
                    or "flight_booking_result" in st.session_state
                )
            ):

                with st.spinner("Booking flight tickets for your group..."):

                    result = book_flight_tool(
                        flight_id=int(selected_flight["flight_id"]),
                        passenger_names=passenger_names
                    )

                    st.session_state["flight_booking_result"] = result

                    st.session_state["flight_options"] = search_flights(
                        source_city=source,
                        destination_city=destination,
                        max_price=st.session_state["search_flight_budget"]
                    )

                    st.rerun()

            if "flight_booking_result" in st.session_state:

                result = st.session_state["flight_booking_result"]

                st.divider()
                st.subheader("Flight Booking Result")

                if "FLIGHT BOOKING CONFIRMED" in result:
                    st.success("All group flight tickets have been confirmed!")
                else:
                    st.error("Flight group booking could not be completed.")

                st.code(result, language="text")

    # =====================================
    # 12. HOTELS
    # =====================================

    with hotel_tab:

        st.header("Available Hotels")

        st.caption(
            "One room accommodates up to three guests."
        )

        st.info(
            f"Your group of {group_size} requires "
            f"{required_rooms} room(s)."
        )

        if not hotels:

            st.warning(
                "No hotels meet your budget and room availability requirements."
            )

        else:

            st.info(
                st.session_state["hotel_recommendation"]
            )

            for hotel in hotels:

                hotel_total = (
                    float(hotel["price_per_night"])
                    * required_rooms
                    * nights
                )

                st.markdown(
                    f"""
                    <div class="trip-card">
                        <h3>🏨 {hotel['hotel_name']}</h3>
                        <p>📍 {hotel['city']}</p>
                        <p>⭐ Rating: {hotel['rating']}/5</p>
                        <p>Price per room per night:
                        <b>{money(hotel['price_per_night'])}</b></p>
                        <p>Available rooms: {hotel['available_rooms']}</p>
                        <p>Rooms required for your group: {required_rooms}</p>
                        <h3>Estimated stay: {money(hotel_total)}</h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            hotel_names = [
                hotel["hotel_name"]
                for hotel in hotels
            ]

            selected_hotel_name = st.selectbox(
                "Select your hotel",
                hotel_names,
                key="selected_hotel_name"
            )

            selected_hotel = next(
                hotel for hotel in hotels
                if hotel["hotel_name"] == selected_hotel_name
            )

            hotel_price = float(
                selected_hotel["price_per_night"]
            )

            hotel_total = (
                hotel_price * required_rooms * nights
            )

            st.divider()

            st.subheader("Hotel Booking Review")

            col1, col2, col3 = st.columns(3)

            col1.metric("Price per room", money(hotel_price))
            col2.metric("Rooms required", required_rooms)
            col3.metric("Total stay cost", money(hotel_total))

            st.write(f"**Hotel:** {selected_hotel_name}")
            st.write(f"**Check-in:** {check_in}")
            st.write(f"**Check-out:** {check_out}")
            st.write(f"**Guests:** {group_size}")

            st.markdown("**Guest names**")

            for index, name in enumerate(passenger_names, start=1):
                st.write(f"{index}. {name}")

            st.warning(
                "This is a simulated hotel reservation. "
                "No real reservation or payment will occur."
            )

            hotel_approval = st.checkbox(
                "I have reviewed the hotel, room and guest details "
                "and approve this booking.",
                key="hotel_booking_approval"
            )

            if st.button(
                "✅ Confirm Group Hotel Booking",
                use_container_width=True,
                disabled=(
                    not hotel_approval
                    or selected_hotel["available_rooms"] < required_rooms
                    or "hotel_booking_result" in st.session_state
                )
            ):

                with st.spinner("Confirming your group hotel reservation..."):

                    result = confirm_booking_tool(
                        city=destination,
                        hotel_name=selected_hotel_name,
                        check_in=check_in.strftime("%Y-%m-%d"),
                        check_out=check_out.strftime("%Y-%m-%d"),
                        guest_names=passenger_names
                    )

                    st.session_state["hotel_booking_result"] = result

                    st.session_state["hotel_options"] = [
                        hotel for hotel in search_hotels(destination)
                        if float(hotel["price_per_night"])
                        <= st.session_state["search_hotel_budget"]
                        and hotel["available_rooms"] >= required_rooms
                    ]

                    st.rerun()

            if "hotel_booking_result" in st.session_state:

                result = st.session_state["hotel_booking_result"]

                st.divider()
                st.subheader("Hotel Booking Result")

                if "HOTEL BOOKING CONFIRMED" in result:
                    st.success("Your group hotel reservation is confirmed!")
                else:
                    st.error("Hotel group booking could not be completed.")

                st.code(result, language="text")

    # =====================================
    # 13. ATTRACTIONS
    # =====================================

    with attraction_tab:

        st.header(f"Explore {destination}")

        st.caption(
            "Attraction fees are estimated per person."
        )

        st.info(
            st.session_state["attraction_recommendation"]
        )

        if not attractions:

            st.warning(
                "No tourist attractions found for this destination."
            )

        else:

            for attraction in attractions:

                st.markdown(
                    f"""
                    <div class="trip-card">
                        <h3>📍 {attraction['attraction_name']}</h3>
                        <p>{attraction['description']}</p>
                        <p><b>Entry fee per person:</b>
                        {money(attraction['entry_fee'])}</p>
                        <p><b>Visit duration:</b>
                        {attraction['duration_hours']} hours</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            per_person_fees = sum(
                float(item["entry_fee"])
                for item in attractions
            )

            group_attraction_fees = (
                per_person_fees * group_size
            )

            total_duration = sum(
                float(item["duration_hours"] or 0)
                for item in attractions
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Entry fees per person",
                money(per_person_fees)
            )

            col2.metric(
                "Group entry fees",
                money(group_attraction_fees)
            )

            col3.metric(
                "Visiting time",
                f"{total_duration:g} hours"
            )

            st.caption(
                "The group estimate assumes every traveller visits "
                "every listed attraction once. These are recommendations "
                "only; no attraction tickets are booked."
            )

    # =====================================
    # 14. TRIP SUMMARY
    # =====================================

    with summary_tab:

        st.header("Your Complete Trip Summary")

        st.write(f"**Route:** {source} → {destination}")
        st.write(f"**Number of travellers:** {group_size}")
        st.write(f"**Hotel dates:** {check_in} to {check_out}")
        st.write(f"**Hotel rooms required:** {required_rooms}")

        st.subheader("Travellers")

        for index, name in enumerate(passenger_names, start=1):
            st.write(f"{index}. {name}")

        # SELECTED FLIGHT

        summary_flight = None

        if flights:

            selected_id = st.session_state.get(
                "selected_flight_id",
                flights[0]["flight_id"]
            )

            summary_flight = next(
                (
                    flight for flight in flights
                    if flight["flight_id"] == selected_id
                ),
                None
            )

        # SELECTED HOTEL

        summary_hotel = None

        if hotels:

            selected_name = st.session_state.get(
                "selected_hotel_name",
                hotels[0]["hotel_name"]
            )

            summary_hotel = next(
                (
                    hotel for hotel in hotels
                    if hotel["hotel_name"] == selected_name
                ),
                None
            )

        flight_cost = (
            float(summary_flight["price"]) * group_size
            if summary_flight else 0
        )

        hotel_cost = (
            float(summary_hotel["price_per_night"])
            * required_rooms
            * nights
            if summary_hotel else 0
        )

        attraction_cost = (
            sum(
                float(item["entry_fee"])
                for item in attractions
            ) * group_size
        )

        estimated_total = (
            flight_cost + hotel_cost + attraction_cost
        )

        st.divider()

        st.subheader("Estimated Group Trip Expenses")

        col1, col2, col3 = st.columns(3)

        col1.metric("Group flights", money(flight_cost))
        col2.metric("Group hotel stay", money(hotel_cost))
        col3.metric("Group attractions", money(attraction_cost))

        st.divider()

        st.metric(
            "Estimated Total Trip Cost",
            money(estimated_total)
        )

        st.caption(
            "This estimate includes flights for all travellers, "
            "the required hotel rooms for all nights, and the entry "
            "fees for all listed attractions for every traveller. "
            "Meals, local transportation and other expenses are excluded."
        )

        st.divider()

        st.subheader("Booking Status")

        flight_confirmed = (
            "FLIGHT BOOKING CONFIRMED"
            in st.session_state.get("flight_booking_result", "")
        )

        hotel_confirmed = (
            "HOTEL BOOKING CONFIRMED"
            in st.session_state.get("hotel_booking_result", "")
        )

        col1, col2 = st.columns(2)

        col1.write(
            "✈️ Flight: "
            + ("Confirmed" if flight_confirmed else "Not booked")
        )

        col2.write(
            "🏨 Hotel: "
            + ("Confirmed" if hotel_confirmed else "Not booked")
        )


# =========================================
# 15. FOOTER
# =========================================

st.divider()

st.markdown(
    """
    <div class="footer">
        <b>TripMate – Multi-Agent Trip Booking Simulator</b>
        <br>
        Python | AutoGen | Google Gemini | MySQL | Streamlit
        <br><br>
        Academic project | All bookings and travel data are simulated.
    </div>
    """,
    unsafe_allow_html=True
)
