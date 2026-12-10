from confluent_kafka import Producer

p = Producer({'bootstrap.servers': 'localhost:9092', 'acks': 'all',
              'retries': 5, 'batch.size': 16384, 'linger.ms': 10})

def callback(err, msg):
    print('Failed:', err) if err else print('Delivered:', msg.value().decode())

for i in range(5):
    p.produce('group-a', f'Payment {i}', callback=callback)
    p.poll(0)
p.flush()
