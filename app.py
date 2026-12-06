import os
import time

import psycopg2
from flask import Flask

app = Flask(__name__)


def get_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )


@app.route("/")
def index():
    conn = None
    for _ in range(10):
        try:
            conn = get_connection()
            break
        except psycopg2.OperationalError:
            time.sleep(2)
    if conn is None:
        return "Cannot connect to database", 500
    cur = conn.cursor()
    cur.execute("SELECT version();")
    version = cur.fetchone()[0]
    cur.close()
    conn.close()
    return "Hello from Flask! Connected to: " + version


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
