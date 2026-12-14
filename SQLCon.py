import os
import mysql.connector

from dotenv import load_dotenv

load_dotenv()

def f_con():
    con=mysql.connector.connect(
        host=os.getenv("DB_LOCAL_HOST"),
        user=os.getenv("DB_LOCAL_USER"),
        password=os.getenv("DB_LOCAL_PASSWORD"),
        database=os.getenv("DB_LOCAL_NAME")
    )
    return con

def f_conRemote():
    con=mysql.connector.connect(
        host=os.getenv("DB_AIVEN_HOST"),
        post=int(os.getenv("DB_AIVEN_PORT")),
        database=os.getenv("DB_AIVEN_NAME"),
        user=os.getenv("DB_AIVEN_USER"),
        password=os.getenv("DB_AIVEN_PASSWORD"),
        sslmode="require",
        options="-c client_encoding=UTF8"
    )
    return con

