from confluent_kafka import Producer, Consumer

# Producer
p = Producer({'bootstrap.servers': 'localhost:9092'})
for i in range(5):
    p.produce('group-a', 'Hello World')
p.flush()
p.close()

# Consumer
c = Consumer({'bootstrap.servers': 'localhost:9092',
               'group.id': 'mygroup', 'auto.offset.reset': 'earliest'})
c.subscribe(['group-a'])

while True:
    msg = c.poll(1)
    if msg and not msg.error():
        print(msg.value().decode())
