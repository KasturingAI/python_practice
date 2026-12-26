import json

from confluent_kafka import Consumer

def consume():
    consumer = Consumer({'bootstrap.servers':'127.0.0.1:9092','group.id':'cons_group'})
    consumer.subscribe(
        topics=['python.client.topic']
    )
    print('Started Consuming')
    while True:
        try:
            messages = consumer.poll(timeout=10)
            if messages is None:
                continue

            print(json.loads(messages.value().decode('utf-8')))
        except Exception as ex:
            print(f'Message COnsmed and exception {ex}')
            break

consume()