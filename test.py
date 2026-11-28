import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# The try, except, finally block in Python is all about handling errors safely and making sure resources are cleaned up
try:
    # Connect to MySQL
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    if connection.is_connected():
        print("Connected to MySQL")
        # In Python’s MySQL libraries (like mysql-connector-python), a cursor is essentially your tool for interacting with the database
        cursor = connection.cursor()

        # The triple quotes (""" or ''') in Python are used for multi-line strings. 
        # They let you write a string that spans multiple lines without needing \n or concatenation.
        create_table_query = """
        CREATE TABLE IF NOT EXISTS Courses (
            courseCode VARCHAR(5) PRIMARY KEY, 
            courseName VARCHAR(30) NOT NULL, 
            level VARCHAR(2) NOT NULL,
            credits INT
        )
        """
        # You can use cursor to execute any SQL query: SELECT, INSERT, UPDATE, DELETE, or CREATE TABLE.
        # Note that cursor in Python MySQL libraries and “cursor” in MySQL itself are slightly different concepts.
        cursor.execute(create_table_query)
        print("Table 'Courses' created successfully")

except Error as e:
    print("Error:", e)

finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection closed")