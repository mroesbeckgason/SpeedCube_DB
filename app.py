import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
import displaysolves

load_dotenv()

try:
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    if connection.is_connected():
        cursor = connection.cursor()

        displaysolves.displaysolves(cursor)
        
        print("Record inserted successfully")

except Error as e:
    print("Error:", e)

finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection closed")