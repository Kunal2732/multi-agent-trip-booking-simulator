
import os
import mysql.connector
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def get_connection():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        return connection

    except mysql.connector.Error as error:
        print("MySQL Connection Error:", error)
        return None


# Test database connection
if __name__ == "__main__":
    db = get_connection()

    if db and db.is_connected():
        print("Successfully connected to MySQL!")

        cursor = db.cursor()
        cursor.execute("SELECT DATABASE(), VERSION()")

        result = cursor.fetchone()

        print("Database:", result[0])
        print("MySQL Version:", result[1])

        cursor.close()
        db.close()

        print("Connection closed successfully.")
