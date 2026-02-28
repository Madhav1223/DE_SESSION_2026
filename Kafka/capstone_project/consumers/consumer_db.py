from confluent_kafka import Consumer
import json
import time
import psycopg2
from datetime import datetime

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="postgres"
)
cur = conn.cursor()

consumer = Consumer({
    "bootstrap.servers": "localhost:19092",
    "group.id": "db",
    "auto.offset.reset": "earliest",
    "enable.auto.commit": True
})

consumer.subscribe(["clickstream"])

buffer = []
last_flush = time.time()

print("🚀 Kafka consumer started. Waiting for messages...")

try:
    while True:
        msg = consumer.poll(0.1)

        if msg is None:
            continue

        if msg.error():
            print(f"❌ Kafka error: {msg.error()}")
            continue

        event = json.loads(msg.value())

        # ✅ PRINT EACH EVENT
        print(f"📥 Consumed: {event}")

        buffer.append(event)

        # Flush to DB every 1 second
        if time.time() - last_flush >= 1 and buffer:
            cur.executemany(
                """
                INSERT INTO clickstream (product, user_id, timestamp)
                VALUES (%s, %s, %s)
                """,
                [
                    (
                        e["product"],
                        e["user_id"],
                        e["timestamp"]
                    )
                    for e in buffer
                ]
            )
            conn.commit()

            # ✅ PRINT DB WRITE INFO
            print(f"💾 Inserted {len(buffer)} events at {datetime.now()}")

            buffer.clear()
            last_flush = time.time()

except KeyboardInterrupt:
    print("🛑 Shutting down consumer...")

finally:
    consumer.close()
    cur.close()
    conn.close()