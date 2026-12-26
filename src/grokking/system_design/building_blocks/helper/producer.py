import json

from confluent_kafka import Producer


def handle_delivery(err, msg):
    if err is not None:
        print(f'Error on Delivery {err}')
        return
    print(f'Message Delivered in on_delivey {msg}')

def delivery_callback(err, msg):
    if err is not None:
        print(f'Error on Delivery {err}')
        return
    print(f'Message Delivered in callback {msg}')

def produce(payload):
    client = Producer({'bootstrap.servers':'127.0.0.1:9092','acks':'all'})
    client.produce(
        topic='python.client.topic',
        key=payload['_id'],
        value=json.dumps(payload).encode('utf-8'),
        on_delivery=handle_delivery,
        callback=delivery_callback
    )
    client.poll(0)
    client.flush()





produce({'_id':'2','Name':'Rohit Raj','Company':'Goldman'})