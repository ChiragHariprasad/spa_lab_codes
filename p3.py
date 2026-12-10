from confluent_kafka import Producer
import json, random

p = Producer({'bootstrap.servers': 'localhost:9092'})

for i in range(5):
    data = {'sensor_id': i, 'temperature': random.randint(20, 50),
            'humidity': random.randint(30, 80)}
    p.produce('group-b', key='sensor', value=json.dumps(data))
    print('Sent:', data)
    if data['temperature'] > 40:
        print('ALERT: High Temperature!')
p.flush()
