from confluent_kafka import Producer

# Kafka broker (external)
broker = 'localhost:19092'

# Configure producer
conf = {'bootstrap.servers': broker}
producer = Producer(**conf)

# Callback for delivery reports
def delivery_report(err, msg):
    if err is not None:
        print(f"Delivery failed: {err}")
    else:
        print(f"Message delivered to {msg.topic()} [{msg.partition()}]")

# Produce messages
# topic = 'test-topic'
topic = 'consumer-group-demo'

for i in range(10):
    producer.produce(topic, value=f'Hello World {i}', callback=delivery_report)

producer.flush()


# for i in range(10):
#     if i%2==0:
#         producer.produce(topic, key="even number haru", value=f'Hello Redpanda {i}', callback=delivery_report)
#     else:
#         producer.produce(topic, key="odd number haru", value=f'Hello Redpanda {i}', callback=delivery_report)
#     # producer.produce(topic, value=f'Hello Kafka {i}', callback=delivery_report)

# # Wait for all messages to be delivered
# producer.flush()
