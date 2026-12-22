import os
import socket
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from html import escape

import pymysql
import psycopg
import psutil
from flask import Flask

app = Flask(__name__)

executor = ThreadPoolExecutor(max_workers=4)
DB_DRIVER = os.getenv("DB_DRIVER", "mysql")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", "3306"))
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

def read_database():
    if DB_DRIVER == "mysql":
        connection = pymysql.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            charset="utf8mb4",
            connect_timeout=2,
            read_timeout=2,
            write_timeout=2
        )

    elif DB_DRIVER == "postgres":
        connection = psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            connect_timeout=2,
            options="-c statement_timeout=2000"
        )

    else:
        raise ValueError("Unsupported database driver")

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM student_record")
            return cursor.fetchall()
    finally:
        connection.close()

def get_ip_addresses():
    addresses = []

    for interface, items in psutil.net_if_addrs().items():
        for item in items:
            if item.family == socket.AF_INET:
                if not item.address.startswith("127."):
                    addresses.append(f"{interface}: {item.address}")

    return ", ".join(addresses)

@app.route("/")
def index():
    future = executor.submit(read_database)

    try:
        rows = future.result(timeout=4)

        result = "<p style='color:green'>Database connected</p>"

        for row in rows:
            result += f"<p>{escape(str(row))}</p>"

    except TimeoutError:
        future.cancel()
        result = "<p style='color:red'>Database timeout</p>"

    except Exception:
        result = "<p style='color:red'>Database connection error</p>"

    return f"""
    <!DOCTYPE html>
    <html lang="uk">
    <head>
        <meta charset="UTF-8">
        <title>Docker Networking - Lab 5</title>
        <style>
            body {{
                font-family: Arial;
                margin: 40px;
                background: #f4f4f4;
            }}
        </style>
    </head>
    <body>
        <h1>Laboratory work 5 - Docker Networking</h1>
        <h2>Новіков Іван</h2>
        <p>Group: 6.1214-пі-2</p>

        <hr>

        <p>Hostname: {socket.gethostname()}</p>
        <p>IPv4: {get_ip_addresses()}</p>
        <p>Database: {DB_DRIVER}</p>
        <p>Database host: {DB_HOST}</p>
        <p>Database port: {DB_PORT}</p>

        <hr>

        <h2>Database records</h2>
        {result}
    </body>
    </html>
    """
app.run(host="0.0.0.0", port=8080)