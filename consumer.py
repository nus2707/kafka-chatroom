from kafka import KafkaConsumer

consumer = KafkaConsumer(
    'chat-room',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    group_id='chat-consumers'
)

print("Chat Consumer started. Listening for messages...\n")

for message in consumer:
    print(f"Friend: {message.value.decode('utf-8')}")
