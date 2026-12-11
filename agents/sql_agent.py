
import mysql.connector

class SQLAgent:

    def __init__(self):

        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Omkar@2005",
            database="ai_data_analyst"
        )

        print("MySQL Connected Successfully!")

if __name__ == "__main__":

    agent = SQLAgent()
