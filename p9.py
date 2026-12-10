import json
from confluent_kafka import Consumer, Producer

c = Consumer({'bootstrap.servers': 'localhost:9092', 'group.id': 'stock-group',
              'auto.offset.reset': 'earliest'})
p = Producer({'bootstrap.servers': 'localhost:9092'})
st = {}
c.subscribe(['group-c'])

while True:
    m = c.poll(1)
    if m and not m.error() and m.key() == b'stock-in':
        x = json.loads(m.value())
        sec = m.timestamp()[1] // 1000
        for w in range(sec-4, sec+1):
            s = st.setdefault((x['ticker'], w), [x['price'], x['price'], 0, 0])
            s[0] = min(s[0], x['price'])
            s[1] = max(s[1], x['price'])
            s[2] += 1
            s[3] += x['price']
            result = (s[0], s[1], s[3]/s[2])
            p.produce('group-c', key=f"stock-out:{x['ticker']}@{w}", value=str(result))
        p.poll(0)



# .\bin\windows\kafka-console-consumer.bat --bootstrap-server localhost:9092 --topic group-c --from-beginning --property print.key=true
