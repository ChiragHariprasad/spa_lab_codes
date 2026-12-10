from confluent_kafka import Consumer, Producer
import json

c = Consumer({'bootstrap.servers': 'localhost:9092',
              'group.id': 'sensor-group', 'auto.offset.reset': 'earliest'})
p = Producer({'bootstrap.servers': 'localhost:9092'})
c.subscribe(['group-b'])

while True:
    msg = c.poll(1)
    if msg and not msg.error() and msg.key() == b'sensor':
        data = json.loads(msg.value().decode())
        print(data)
        if data['temperature'] > 40:
            alert = {'sensor_id': data['sensor_id'],
                     'temperature': data['temperature'],
                     'alert': 'HIGH TEMPERATURE'}
            p.produce('group-b', key='alert', value=json.dumps(alert))
            print(alert)
    p.poll(0)
