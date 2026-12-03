# ✈️ TripMate – Multi-Agent Travel Planner

**An AI-powered travel planning application built using Python, AutoGen, Google Gemini, Streamlit and MySQL.**

[🚀 Live Demo](https://multi-agent-trip-booking-simulator-srxvpjwuaxektc5flkdvbt.streamlit.app/) | [📂 GitHub Repository](https://github.com/Kunal2732/multi-agent-trip-booking-simulator)

---

## 📌 Overview

TripMate is a multi-agent travel planning application designed to simplify the process of organizing trips.

It uses specialized AI agents to assist users with flight searches, hotel recommendations, tourist attraction discovery and travel itinerary planning.

The application combines AI-powered assistance with database integration to provide a unified travel planning experience.

It also includes simulated booking functionality for demonstrating travel booking workflows.

## ✨ Features

- ✈️ **Flight Search:** Search available flights between destinations.
- 🏨 **Hotel Search:** Explore hotels and compare accommodation prices.
- 🏛️ **Tourist Attractions:** Discover popular attractions and activities.
- 🤖 **Multi-Agent AI System:** Uses specialized agents for different travel-related tasks.
- 🗺️ **Travel Itinerary Planning:** Generate organized travel plans.
- 🎫 **Simulated Bookings:** Demonstrates flight, hotel and attraction booking workflows.
- 🗄️ **Database Integration:** Stores and retrieves travel information.
- 🌐 **Cloud Deployment:** Access the application through a web browser.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| AutoGen | Multi-agent orchestration |
| Google Gemini | AI model |
| Streamlit | Web application interface |
| MySQL | Database |
| TiDB Cloud | Cloud database hosting |
| MySQL Connector | Python database connectivity |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Application deployment |

## 🤖 Multi-Agent Architecture

TripMate uses specialized agents to divide travel planning tasks into smaller responsibilities.

The agents work together through the application workflow to assist with:

1. Flight-related searches.
2. Hotel recommendations.
3. Tourist attraction discovery.
4. Travel itinerary generation.

This approach separates responsibilities and makes the application easier to maintain and extend.

## 🗄️ Database Structure

The application uses a database named `travel_booking`.

It contains seven tables:

| Table | Description |
|---|---|
| `flights` | Stores flight information |
| `flight_bookings` | Stores simulated flight bookings |
| `attractions` | Stores tourist attraction information |
| `attraction_bookings` | Stores simulated attraction bookings |
| `destinations` | Stores destination details |
| `hotels` | Stores hotel information |
| `bookings` | Stores hotel booking records |

The database includes sample records for Jaipur, Goa, Manali and Mumbai.

## 📂 Project Structure

```text
multi-agent-trip-booking-simulator/
│
├── agents.py
├── app.py
├── connection.py
├── database.py
├── tools.py
├── workflow.py
│
├── Trip_booking.sql
├── requirements.txt
├── README.md
├── .gitignore
└── tidb-ca.pem
```

### Main Files

| File | Description |
|---|---|
| `agents.py` | Defines AI agents and model configuration |
| `app.py` | Main Streamlit application |
| `connection.py` | Handles database connections |
| `database.py` | Contains database operations |
| `tools.py` | Provides tools used by the agents |
| `workflow.py` | Coordinates the travel planning workflow |
| `Trip_booking.sql` | Database schema and sample data |
| `requirements.txt` | Python dependencies |
| `tidb-ca.pem` | CA certificate for secure TiDB connections |

## ⚙️ Installation and Setup

Follow these steps to run TripMate locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Kunal2732/multi-agent-trip-booking-simulator.git
```

### 2. Open the Project Directory

```bash
cd multi-agent-trip-booking-simulator
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project directory.

Add your own credentials:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=travel_booking

GEMINI_API_KEY=your_gemini_api_key
```

Replace the example values with your actual local MySQL and Gemini credentials.

### 6. Set Up the Database

1. Open MySQL Workbench.
2. Connect to your local MySQL server.
3. Open `Trip_booking.sql`.
4. Execute the SQL script.
5. Verify that the `travel_booking` database and its tables have been created.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will normally open at:

```text
http://localhost:8501
```

## 🌐 Live Deployment

TripMate is deployed using **Streamlit Community Cloud**.

Try the live application:

**[🚀 Launch TripMate](https://multi-agent-trip-booking-simulator-srxvpjwuaxektc5flkdvbt.streamlit.app/)**

The deployed application uses:

- Streamlit Community Cloud for hosting.
- TiDB Cloud for database connectivity.
- Streamlit Secrets for managing credentials.
- Google Gemini for AI-powered functionality.

## 🔐 Security

- API keys and database passwords are stored in environment variables or Streamlit Secrets.
- The `.env` file is excluded from Git using `.gitignore`.
- Database connections use TLS certificate verification for TiDB Cloud.
- Credentials should never be committed to the public repository.

## ⚠️ Project Limitations

- Flight, hotel and attraction information is based on the configured database and application functionality.
- Booking functionality is simulated for demonstration purposes.
- The application does not issue real airline tickets or hotel reservations.
- No real payments are processed.
- Prices and availability should not be treated as live provider inventory.

## 🚀 Future Enhancements

- Integration with real flight and hotel APIs.
- Live travel availability and pricing.
- Real booking provider integration.
- Payment gateway integration.
- More advanced itinerary customization.
- Additional AI agents for budgeting and travel recommendations.
- Improved user authentication and booking history.

## 👨‍💻 Author

**Kunal Goyal**

- GitHub: [Kunal2732](https://github.com/Kunal2732)
- Project Repository: [Multi-Agent Trip Booking Simulator](https://github.com/Kunal2732/multi-agent-trip-booking-simulator)
- Live Application: [TripMate](https://multi-agent-trip-booking-simulator-srxvpjwuaxektc5flkdvbt.streamlit.app/)

---

**Built with ❤️ using Python, AI Agents and Streamlit.**