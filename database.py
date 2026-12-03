
from connection import get_connection
import math


def get_destinations():
    """Retrieve all available destinations."""

    db = get_connection()
    if not db:
        return []

    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM destinations")
        return cursor.fetchall()
    finally:
        cursor.close()
        db.close()


def search_hotels(city):
    """Find available hotels in a selected city."""

    db = get_connection()
    if not db:
        return []

    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT *
            FROM hotels
            WHERE LOWER(city) = LOWER(%s)
              AND available_rooms > 0
            ORDER BY price_per_night ASC
            """,
            (city,)
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        db.close()


def search_flights(source_city, destination_city, max_price=100000):
    """Find available flights within the given budget."""

    db = get_connection()
    if not db:
        return []

    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT *
            FROM flights
            WHERE LOWER(source_city) = LOWER(%s)
              AND LOWER(destination_city) = LOWER(%s)
              AND price <= %s
              AND available_seats > 0
            ORDER BY price ASC
            """,
            (source_city, destination_city, max_price)
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        db.close()


def search_attractions(city):
    """Find tourist attractions in a selected city."""

    db = get_connection()
    if not db:
        return []

    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute(
            """
            SELECT *
            FROM attractions
            WHERE LOWER(city) = LOWER(%s)
              AND available_tickets > 0
            ORDER BY entry_fee ASC
            """,
            (city,)
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        db.close()


def book_flights_group(flight_id, passenger_names):
    """
    Book multiple passengers on one flight.

    All tickets are created in one transaction.
    If seats are insufficient, no bookings are created.
    """

    passenger_names = [
        name.strip()
        for name in passenger_names
        if name and name.strip()
    ]

    if not passenger_names:
        return {
            "success": False,
            "message": "At least one passenger name is required."
        }

    if len(passenger_names) > 5:
        return {
            "success": False,
            "message": "Maximum group size is 5."
        }

    db = get_connection()

    if not db:
        return {
            "success": False,
            "message": "Database connection failed."
        }

    cursor = db.cursor(dictionary=True)

    try:
        db.start_transaction()

        cursor.execute(
            """
            SELECT flight_id, airline, flight_number,
                   source_city, destination_city,
                   departure_time, arrival_time,
                   price, available_seats
            FROM flights
            WHERE flight_id = %s
            FOR UPDATE
            """,
            (flight_id,)
        )

        flight = cursor.fetchone()

        if not flight:
            db.rollback()
            return {
                "success": False,
                "message": "Flight not found."
            }

        group_size = len(passenger_names)

        if flight["available_seats"] < group_size:
            db.rollback()
            return {
                "success": False,
                "message": (
                    f"Only {flight['available_seats']} seats are available. "
                    f"Your group needs {group_size} seats."
                )
            }

        cursor.execute(
            """
            UPDATE flights
            SET available_seats = available_seats - %s
            WHERE flight_id = %s
            """,
            (group_size, flight_id)
        )

        bookings = []

        for passenger in passenger_names:
            cursor.execute(
                """
                INSERT INTO flight_bookings
                (flight_id, passenger_name, booking_status)
                VALUES (%s, %s, 'Confirmed')
                """,
                (flight_id, passenger)
            )

            bookings.append({
                "booking_id": cursor.lastrowid,
                "passenger_name": passenger
            })

        db.commit()

        return {
            "success": True,
            "flight": flight,
            "bookings": bookings,
            "group_size": group_size,
            "ticket_price": float(flight["price"]),
            "total_fare": float(flight["price"]) * group_size,
            "remaining_seats": flight["available_seats"] - group_size
        }

    except Exception as error:
        db.rollback()
        return {
            "success": False,
            "message": str(error)
        }

    finally:
        cursor.close()
        db.close()


def book_flight(flight_id, passenger_name):
    """Backward-compatible single-passenger booking."""

    result = book_flights_group(
        flight_id,
        [passenger_name]
    )

    if not result["success"]:
        return result

    booking = result["bookings"][0]

    return {
        "success": True,
        "booking_id": booking["booking_id"],
        "flight_id": result["flight"]["flight_id"],
        "airline": result["flight"]["airline"],
        "flight_number": result["flight"]["flight_number"],
        "source_city": result["flight"]["source_city"],
        "destination_city": result["flight"]["destination_city"],
        "price": result["ticket_price"],
        "available_seats": result["remaining_seats"],
        "passenger_name": passenger_name,
        "message": "Flight booked successfully!"
    }


def book_hotel_group(
    city,
    hotel_name,
    check_in,
    check_out,
    guest_names
):
    """
    Book hotel rooms for a group.

    Each room accommodates up to 3 guests.
    One hotel reservation stores all guest names.
    """

    guest_names = [
        name.strip()
        for name in guest_names
        if name and name.strip()
    ]

    if not guest_names:
        return {
            "success": False,
            "message": "At least one guest name is required."
        }

    if len(guest_names) > 5:
        return {
            "success": False,
            "message": "Maximum group size is 5."
        }

    if check_out <= check_in:
        return {
            "success": False,
            "message": "Check-out must be after check-in."
        }

    nights = (check_out - check_in).days
    guest_count = len(guest_names)
    rooms_needed = math.ceil(guest_count / 3)

    db = get_connection()

    if not db:
        return {
            "success": False,
            "message": "Database connection failed."
        }

    cursor = db.cursor(dictionary=True)

    try:
        db.start_transaction()

        cursor.execute(
            """
            SELECT hotel_id, hotel_name, city,
                   price_per_night, available_rooms
            FROM hotels
            WHERE LOWER(city) = LOWER(%s)
              AND hotel_name = %s
            FOR UPDATE
            """,
            (city, hotel_name)
        )

        hotel = cursor.fetchone()

        if not hotel:
            db.rollback()
            return {
                "success": False,
                "message": "Hotel not found."
            }

        if hotel["available_rooms"] < rooms_needed:
            db.rollback()
            return {
                "success": False,
                "message": (
                    f"Only {hotel['available_rooms']} rooms are available. "
                    f"Your group requires {rooms_needed} rooms."
                )
            }

        cursor.execute(
            """
            UPDATE hotels
            SET available_rooms = available_rooms - %s
            WHERE hotel_id = %s
              AND available_rooms >= %s
            """,
            (
                rooms_needed,
                hotel["hotel_id"],
                rooms_needed
            )
        )

        if cursor.rowcount != 1:
            db.rollback()
            return {
                "success": False,
                "message": "Room availability changed. Please retry."
            }

        room_price = float(hotel["price_per_night"])
        total_cost = room_price * rooms_needed * nights

        guest_names_text = ", ".join(guest_names)

        cursor.execute(
            """
            INSERT INTO bookings
            (
                destination,
                hotel_name,
                check_in,
                check_out,
                total_cost,
                booking_status,
                guest_count,
                rooms_booked,
                guest_names
            )
            VALUES (%s, %s, %s, %s, %s, 'Confirmed', %s, %s, %s)
            """,
            (
                city,
                hotel_name,
                check_in,
                check_out,
                total_cost,
                guest_count,
                rooms_needed,
                guest_names_text
            )
        )

        booking_id = cursor.lastrowid

        db.commit()

        return {
            "success": True,
            "booking_id": booking_id,
            "hotel_name": hotel_name,
            "city": city,
            "check_in": str(check_in),
            "check_out": str(check_out),
            "nights": nights,
            "guest_count": guest_count,
            "guest_names": guest_names,
            "rooms_booked": rooms_needed,
            "price_per_room": room_price,
            "total_cost": total_cost,
            "message": "Hotel group booking confirmed."
        }

    except Exception as error:
        db.rollback()
        return {
            "success": False,
            "message": str(error)
        }

    finally:
        cursor.close()
        db.close()
