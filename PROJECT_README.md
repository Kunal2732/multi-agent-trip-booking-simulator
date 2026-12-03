# Multi-Agent Trip Booking Simulator

A Python-based travel planning and booking simulation built using Streamlit, AutoGen, Google Gemini, and MySQL.

The project explores how multiple AI agents can assist with different parts of a travel-planning workflow.

## Project Overview

The application is designed around three travel components:

- Flight search
- Hotel search
- Tourist attraction discovery

The goal is to coordinate these components into a convenient travel-planning experience.

## Technology Stack

- Python
- Streamlit
- Microsoft AutoGen
- Google Gemini API
- MySQL
- mysql-connector-python

## Project Structure

```text
Multi_Agent_Trip_Booking/
│
├── agents.py
├── app.py
├── connection.py
├── database.py
├── tools.py
├── workflow.py
├── Trip_booking.sql
├── requirements.txt
├── .gitignore
└── README.md
```

## Database

The project uses MySQL with the database name:

`travel_booking`

The SQL file contains the database schema and sample data used by the simulator.

## Local Setup

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Open the project folder:

   ```bash
   cd Multi_Agent_Trip_Booking
   ```

3. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

4. Activate it on Windows:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

5. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

6. Create a `.env` file in the project directory and configure your credentials:

   ```env
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=your_mysql_username
   DB_PASSWORD=your_mysql_password
   DB_NAME=travel_booking

   GEMINI_API_KEY=your_gemini_api_key
   ```

7. Create the MySQL database and tables using `Trip_booking.sql`.

8. Start the application:

   ```bash
   python -m streamlit run app.py
   ```

## Important Notes

- This is a personal learning and portfolio project.
- Flight, hotel, and attraction information uses sample database data.
- Bookings are simulations, not confirmed reservations with real providers.
- No real payments are processed.
- API keys and database credentials must be kept private and must never be committed to GitHub.

## Project Status

This project is under development. Features and deployment configuration may evolve as development continues.