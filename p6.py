from confluent_kafka import Producer

p = Producer({'bootstrap.servers': 'localhost:9092',
              'transactional.id': 'payment-transaction'})
p.init_transactions()

try:
    p.begin_transaction()
    p.produce('group-a', 'Debit: 1000')
    p.produce('group-a', 'Credit: 1000')
    p.commit_transaction()
    print('Transaction Successful')
except Exception as e:
    p.abort_transaction()
    print('Transaction Failed:', e)
