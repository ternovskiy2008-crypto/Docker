import os
import time

import psycopg2
import redis
from flask import Flask, jsonify

app = Flask(__name__)

cache = redis.Redis(host=os.environ["REDIS_HOST"], port=6379, decode_responses=True)


def get_connection():
    for _ in range(15):
        try:
            return psycopg2.connect(
                host=os.environ["DB_HOST"],
                dbname=os.environ["DB_NAME"],
                user=os.environ["DB_USER"],
                password=os.environ["DB_PASSWORD"],
            )
        except psycopg2.OperationalError:
            time.sleep(2)
    raise RuntimeError("Cannot connect to database")


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS visits (id SERIAL PRIMARY KEY, visited_at TIMESTAMP DEFAULT NOW())")
    conn.commit()
    cur.close()
    conn.close()


@app.route("/api/visits")
def visits():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO visits DEFAULT VALUES")
    conn.commit()
    cur.execute("SELECT COUNT(*) FROM visits")
    db_count = cur.fetchone()[0]
    cur.close()
    conn.close()
    cache_count = cache.incr("visits")
    return jsonify(db=db_count, redis=cache_count)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
