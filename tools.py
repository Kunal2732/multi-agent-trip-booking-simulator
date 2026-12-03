
from datetime import datetime

from database import (
    search_hotels,
    search_flights,
    search_attractions,
    book_flights_group,
    book_hotel_group
)


# =========================================
# HOTEL SEARCH TOOL
# =========================================

def search_hotels_tool(city: str, max_price: float = 100000) -> str:

    hotels = search_hotels(city)

    filtered_hotels = [
        hotel for hotel in hotels
        if float(hotel["price_per_night"]) <= max_price
    ]

    if not filtered_hotels:
        return f"No hotels found in {city} within the given budget."

    return "\n".join(
        f"Hotel: {hotel['hotel_name']}, "
        f"City: {hotel['city']}, "
        f"Price per night: Rs. {hotel['price_per_night']}, "
        f"Rating: {hotel['rating']}, "
        f"Available rooms: {hotel['available_rooms']}"
        for hotel in filtered_hotels
    )


# =========================================
# HOTEL GROUP BOOKING TOOL
# =========================================

def confirm_booking_tool(
    city: str,
    hotel_name: str,
    check_in: str,
    check_out: str,
    guest_names: list[str] | None = None
) -> str:
    """
    Confirm a simulated group hotel booking.

    Maximum 3 guests per room.
    """

    try:
        start_date = datetime.strptime(
            check_in, "%Y-%m-%d"
        ).date()

        end_date = datetime.strptime(
            check_out, "%Y-%m-%d"
        ).date()

    except ValueError:
        return "Error: Dates must use YYYY-MM-DD format."

    if end_date <= start_date:
        return "Error: Check-out must be after check-in."

    if not guest_names:
        return "Error: Guest names are required."

    result = book_hotel_group(
        city=city,
        hotel_name=hotel_name,
        check_in=start_date,
        check_out=end_date,
        guest_names=guest_names
    )

    if not result["success"]:
        return f"Hotel booking failed: {result['message']}"

    guests = "\n".join(
        f"{index}. {name}"
        for index, name in enumerate(
            result["guest_names"], start=1
        )
    )

    return (
        "\n========== HOTEL BOOKING CONFIRMED ==========\n"
        f"Booking ID: {result['booking_id']}\n"
        f"Hotel: {result['hotel_name']}\n"
        f"Destination: {result['city']}\n"
        f"Check-in: {result['check_in']}\n"
        f"Check-out: {result['check_out']}\n"
        f"Nights: {result['nights']}\n"
        f"Guests: {result['guest_count']}\n"
        f"Rooms reserved: {result['rooms_booked']}\n"
        f"Price per room per night: Rs. {result['price_per_room']:.2f}\n"
        f"Total cost: Rs. {result['total_cost']:.2f}\n"
        f"\nGuest names:\n{guests}\n"
        "Status: Confirmed\n"
        "Payment: Not processed (simulation only)\n"
        "============================================="
    )


# =========================================
# FLIGHT SEARCH TOOL
# =========================================

def search_flights_tool(
    source_city: str,
    destination_city: str,
    max_price: float = 100000
) -> str:

    flights = search_flights(
        source_city,
        destination_city,
        max_price
    )

    if not flights:
        return (
            f"No flights found from {source_city} "
            f"to {destination_city} within the budget."
        )

    return "\n".join(
        f"Airline: {flight['airline']}, "
        f"Flight Number: {flight['flight_number']}, "
        f"From: {flight['source_city']}, "
        f"To: {flight['destination_city']}, "
        f"Departure: {flight['departure_time']}, "
        f"Arrival: {flight['arrival_time']}, "
        f"Price: Rs. {flight['price']}, "
        f"Available Seats: {flight['available_seats']}"
        for flight in flights
    )


# =========================================
# ATTRACTION SEARCH TOOL
# =========================================

def search_attractions_tool(city: str) -> str:

    attractions = search_attractions(city)

    if not attractions:
        return f"No attractions found in {city}."

    return "\n".join(
        f"Attraction: {item['attraction_name']}, "
        f"City: {item['city']}, "
        f"Description: {item['description']}, "
        f"Entry Fee: Rs. {item['entry_fee']}, "
        f"Duration: {item['duration_hours']} hours, "
        f"Available Tickets: {item['available_tickets']}"
        for item in attractions
    )


# =========================================
# FLIGHT GROUP BOOKING TOOL
# =========================================

def book_flight_tool(
    flight_id: int,
    passenger_names: list[str]
) -> str:
    """
    Book the selected flight for all passengers.
    All passenger tickets are committed together.
    """

    if not passenger_names:
        return "Booking failed: Passenger names are required."

    result = book_flights_group(
        flight_id=int(flight_id),
        passenger_names=passenger_names
    )

    if not result["success"]:
        return f"Booking failed: {result['message']}"

    flight = result["flight"]

    ticket_details = "\n".join(
        f"Passenger: {booking['passenger_name']} | "
        f"Booking ID: {booking['booking_id']}"
        for booking in result["bookings"]
    )

    return (
        "\n========== FLIGHT BOOKING CONFIRMED ==========\n"
        f"Airline: {flight['airline']}\n"
        f"Flight Number: {flight['flight_number']}\n"
        f"Route: {flight['source_city']} to {flight['destination_city']}\n"
        f"Departure: {flight['departure_time']}\n"
        f"Arrival: {flight['arrival_time']}\n"
        f"Number of passengers: {result['group_size']}\n"
        f"Price per ticket: Rs. {result['ticket_price']:.2f}\n"
        f"Total fare: Rs. {result['total_fare']:.2f}\n"
        f"Remaining seats: {result['remaining_seats']}\n"
        "\nPASSENGER TICKETS:\n"
        f"{ticket_details}\n"
        "Status: Confirmed\n"
        "Payment: Not processed (simulation only)\n"
        "=============================================="
    )
