
import mysql.connector

class DatabaseConnection:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="India@11",
            database="company"
        )
       # self.connection.autocommit=True

        self.cursor = self.connection.cursor(dictionary=True)
        print("Database connection established")

# Create a single instance to share across your app
db = DatabaseConnection()