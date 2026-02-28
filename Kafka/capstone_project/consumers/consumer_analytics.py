from confluent_kafka import Consumer
import json
from collections import defaultdict
import os

consumer = Consumer({
    "bootstrap.servers": "localhost:19092",
    "group.id": "analytics",
    "auto.offset.reset": "earliest"
})

consumer.subscribe(["clickstream"])

counts = defaultdict(int)

while True:
    msg = consumer.poll(0.1)

    if msg and not msg.error():
        event = json.loads(msg.value())
        counts[event["product"]] += 1

        os.system("clear")
        print("📊 Real-Time Clickstream Analytics\n")
        for product, count in counts.items():
            print(f"{product:12s} | {'█' * count} ({count})")