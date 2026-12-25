
import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

try:
    connection = pymysql.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="fraudshield",
        port=3306
    )

    print("FraudShield Database Connected Successfully!")
    connection.close()

except Exception as e:
    print("Connection Failed:", e)
