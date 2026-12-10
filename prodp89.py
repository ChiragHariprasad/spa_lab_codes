from confluent_kafka import Producer
import json

p = Producer({'bootstrap.servers': 'localhost:9092'})

# P8: Word Count input
for msg in ['Kafka makes streaming easy',
            'Kafka makes data easy']:
    p.produce('group-c', key='word-in', value=msg)
    print("Word sent:", msg)

# P9: Stock Analysis input
for ticker, price in [('TCS', 3500), ('INFY', 1800),
                      ('TCS', 3550), ('INFY', 1850)]:
    data = {'ticker': ticker, 'price': price}
    p.produce('group-c', key='stock-in', value=json.dumps(data))
    print("Stock sent:", data)

p.flush()
print("All messages sent!")