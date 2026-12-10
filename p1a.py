from confluent_kafka import Producer, Consumer

# Producer
p = Producer({'bootstrap.servers': 'localhost:9092'})
for i in range(5):
    p.produce('group-a', 'Hello World')
p.flush()
p.close()
