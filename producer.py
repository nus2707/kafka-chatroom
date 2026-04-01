from kafka import KafkaProducer
import time

producer = KafkaProducer(bootstrap_servers='localhost:9092')

print("Chat Producer started. Type your messages below:")

while True:
    msg = input("You: ")
    if msg.lower() == "exit":
        break
    producer.send('chat-room', msg.encode('utf-8'))
    producer.flush()
    print("Message sent!")
    time.sleep(0.5)

producer.close()
