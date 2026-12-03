
import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    try:
        # First, check for cloud credentials in Streamlit Secrets
        db_config = None

        try:
            import streamlit as st

            if "DB_HOST" in st.secrets:
                db_config = {
                    "host": st.secrets["DB_HOST"],
                    "port": int(st.secrets.get("DB_PORT", 4000)),
                    "user": st.secrets["DB_USER"],
                    "password": st.secrets["DB_PASSWORD"],
                    "database": st.secrets["DB_NAME"],
                    "ssl_ca": os.path.join(
                        os.path.dirname(os.path.abspath(__file__)),
                        "tidb-ca.pem"
                        ),
                    "ssl_verify_cert": True,
                    "ssl_verify_identity": True,
                    "connection_timeout": 15,
                    "use_pure": True
                }

        except Exception:
            db_config = None

        # If cloud credentials are unavailable, use local .env
        if db_config is None:
            db_config = {
                "host": os.getenv("DB_HOST"),
                "port": int(os.getenv("DB_PORT", 3306)),
                "user": os.getenv("DB_USER"),
                "password": os.getenv("DB_PASSWORD"),
                "database": os.getenv("DB_NAME"),
                "connection_timeout": 15
            }

            ca_path = os.getenv("CA_PATH")

            if ca_path:
                db_config.update({
                    "ssl_ca": ca_path,
                    "ssl_verify_cert": True,
                    "ssl_verify_identity": True
                })

        connection = mysql.connector.connect(**db_config)

        return connection

    except Exception as error:
        print("Database Connection Error:", error)
        return None


# Test database connection
if __name__ == "__main__":
    db = get_connection()

    if db and db.is_connected():
        print("Successfully connected to database!")

        cursor = db.cursor()
        cursor.execute("SELECT DATABASE(), VERSION()")

        result = cursor.fetchone()

        print("Database:", result[0])
        print("Database Version:", result[1])

        cursor.close()
        db.close()

        print("Connection closed successfully.")
