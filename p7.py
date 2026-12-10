from confluent_kafka import Consumer

c = Consumer({'bootstrap.servers': 'localhost:9092', 'group.id': 'manual-group',
              'auto.offset.reset': 'earliest', 'enable.auto.commit': False})
c.subscribe(['group-a'])

while True:
    msg = c.poll(1)
    if msg and not msg.error():
        print('Processed:', msg.value().decode())
        c.commit(message=msg, asynchronous=False)
        print('Offset Committed')
