from confluent_kafka import Consumer, Producer

c = Consumer({'bootstrap.servers': 'localhost:9092', 'group.id': 'word-group',
              'auto.offset.reset': 'earliest'})
p = Producer({'bootstrap.servers': 'localhost:9092'})
count = {}
c.subscribe(['group-c'])

while True:
    msg = c.poll(1)
    if msg and not msg.error() and msg.key() == b'word-in':
        words = msg.value().decode().lower().split()
        for word in words:
            count[word] = count.get(word, 0) + 1
            p.produce('group-c', key='word-out', value=f'{word}: {count[word]}')
        p.flush()

# .\bin\windows\kafka-console-consumer.bat --bootstrap-server localhost:9092 --topic group-c --from-beginning --property print.key=true
