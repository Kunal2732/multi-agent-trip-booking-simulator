
import asyncio

from agents import (
    create_model_client,
    create_search_agent,
    create_negotiation_agent,
    create_confirmation_agent
)

from tools import search_hotels_tool


async def run_trip_workflow(
    city,
    max_price,
    check_in,
    check_out,
    selected_hotel=None,
    booking_approved=False
):
    model_client = create_model_client()

    try:
        # --------------------------------
        # STEP 1: SEARCH AGENT
        # --------------------------------

        print("\n========== SEARCH AGENT ==========\n")

        search_agent = create_search_agent(model_client)

        search_response = await search_agent.run(
            task=f"""
            Find available hotels in {city}.
            Maximum budget per night: Rs. {max_price}.
            Use the hotel search tool.
            Show the available hotel details.
            """
        )

        for message in search_response.messages:
            if message.source == "SearchAgent":
                print(message.content)

        # Retrieve trusted hotel data for the next stage.
        hotels = search_hotels_tool(city, max_price)

        if hotels.startswith("No hotels found"):
            print("\nNo suitable hotels available.")
            return

        # --------------------------------
        # STEP 2: NEGOTIATION AGENT
        # --------------------------------

        print("\n========== NEGOTIATION AGENT ==========\n")

        negotiation_agent = create_negotiation_agent(model_client)

        negotiation_response = await negotiation_agent.run(
            task=f"""
            Evaluate these available hotel options:

            {hotels}

            Customer destination: {city}
            Customer maximum budget per night: Rs. {max_price}

            Compare prices and ratings.
            Recommend the best value-for-money hotel.
            Explain your recommendation.
            Do not invent any information.
            """
        )

        for message in negotiation_response.messages:
            if message.source == "NegotiationAgent":
                print(message.content)

        # --------------------------------
        # STEP 3: USER APPROVAL
        # --------------------------------

        if not selected_hotel:
            print("\n========== BOOKING APPROVAL ==========")
            print("No hotel has been selected for booking yet.")
            print("Please select a hotel and approve the booking.")
            return

        if not booking_approved:
            print("\nBooking not confirmed: user approval is required.")
            return

        # --------------------------------
        # STEP 4: CONFIRMATION AGENT
        # --------------------------------

        print("\n========== CONFIRMATION AGENT ==========\n")

        confirmation_agent = create_confirmation_agent(model_client)

        confirmation_response = await confirmation_agent.run(
            task=f"""
            The customer has explicitly approved this
            simulated hotel booking.

            Destination: {city}
            Hotel: {selected_hotel}
            Check-in: {check_in}
            Check-out: {check_out}
            One room is requested.

            Use confirm_booking_tool to validate and
            save the booking in MySQL.

            Report the actual result from the tool.
            """
        )

        for message in confirmation_response.messages:
            if message.source == "ConfirmationAgent":
                print(message.content)

    finally:
        await model_client.close()


if __name__ == "__main__":

    asyncio.run(
        run_trip_workflow(
            city="Jaipur",
            max_price=3000,
            check_in="2026-12-15",
            check_out="2026-12-17"
        )
    )
