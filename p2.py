from confluent_kafka import Producer

p = Producer({'bootstrap.servers': 'localhost:9092'})

def callback(err, msg):
    print('Failed:', err) if err else print('Delivered:', msg.topic())

for i in range(5):
    p.produce('group-a', f'Message {i}', callback=callback)
    p.poll(0)
p.flush()
