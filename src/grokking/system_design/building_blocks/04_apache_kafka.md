### What is Kafka?
Kafka is an open-source data streaming platform that supports fast and real-time streaming of messages between producers and consumers. Using Kafka, multiple producers can publish messages to the same topic and the same message can be consumed by the multiple consumers as kafka has the ability to store the messages for a retention number of days.

### Fundamental units of Kafka

- **Partitions** → It is the most fundamental unit of Kafka which holds the messages sent from the producer over Kafka.
- **Topics** → Multiple partitions contribute to create a Topic which is identified by the producers to send the message and consumers to consume the messages from.
- **Producer** → Producer is a Client that is invoking the Kafka API to send the messages or data to the Topic within kafka.
- **Consumer** → Consumer is a client that subscribes the topic to consume the message from the topic.
- **Broker** → Single unit of node / server that contains Topics along with the Producer and consumer is known as Broker.
- **Cluster** → Multiple brokers (master and slave) forms a Cluster, where one node (broker) acts as master and other brokers acts as followers where master broker will interacts with the clients and followers are used to replicate the messages among themselves so that in case of any network failure of master, any one of the follower will become master and run the flow.
- **Zookeeper** → It is an orchestration manager that orchestrates and manages the brkers among clusters and entire Kafka Cluster.

```mermaid
flowchart LR
    subgraph Topic [Topic]
        P1[Partition 1]
        P2[Partition 2]
        P3[Partition 3]
        
    end
    A1[Producer 1] --> Topic
    A2[Producer 2] --> Topic
    A3[Producer 3] --> Topic
    Topic --> C1[Consumer 1]
    Topic --> C2[Consumer 2]
```


### Admin Command for Kafka

**Kafka CLI Commands to alter Producers / Consumers and Topics or Groups** 

| Kafka Property         | Flag                                                                                                         | Description                                                                                                                  | Example                                                                                                                                                              |
|------------------------|--------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| kafka-topics           | --bootstrap-server                                                                                           | It is used to specifiy the broker/cluster and port details on which Kafka Service is running                                 | kafka-topics --bootstrap-server 127.0.0.1:9092                                                                                                                       |
| kafka-topics           | --create --if-not-exists --partitions <num_partition> --replication-factor <num_factor> --topic <topic_name> | It is used to create the topic within the bootstrap server                                                                   | kafka-topics --bootstrap-server 127.0.0.1:9092 --create --if-not-exists --partitions 1 --replication-factor 1 --topic <topic_name>                                   |
| kafka-topics           | --list                                                                                                       | It is used to list down the topics present under current cluster / broker                                                    | kafka-topics --bootstrap-server 127.0.0.1:9092 --list                                                                                                                |
| kafka-console-producer | --bootstrap-server                                                                                           | It is used to specify the broker/cluster to which producer intended to connect                                               | kafka-console-producer --bootstrap-server 127.0.0.1:9092 --topic <topic_name_intended_to_connect>                                                                    |
| kafka-console-producer | --producer.config                                                                                            | It is used to load the properties of producer configs from and external file and set it for the producer                     | kafka-console-producer --bootstrap-server 127.0.0.1:9092 --topic <topic_name> --producer.config <file_path>                                                          |
| kafka-console-producer | --producer-property                                                                                          | It is used to set the direct property for the producer over the topic on whcih producer is intended to perform the operation | kafka-console-producer --bootstrap-server 127.0.0.1:9092 --topic <topic_name> --producer-property <key>=<value>                                                      |
| kafka-console-consumer | --bootstrap-server                                                                                           | It is used to configure the broker/cluster and port to which the consumer listens to                                         | kafka-console-consumer --bootstrap-server 127.0.0.1:9092 --topic <topic_name>                                                                                        |
| kafka-console-consumer | --from-beginning                                                                                             | It is used to configure the consumer to read the mesages from the beginning                                                  | kafka-console-consumer --bootstrap-server 127.0.0.1:9092 --topic <topic_name> --from-beginning                                                                       | 
| kafka-console-consumer | --group                                                                                                      | It assigns the consumer to a group, where all the consumers shares common property                                           | kafka-console-consumer --bootstrap-server 127.0.0.1:9092 --group cons_group --topic <topic_name> --from-beginning                                                    |
| kafka-console-consumer | --partition & --offset                                                                                       | Reads from specific partition and exact offset                                                                               | kafka-console-consumer --bootstrap-server 127.0.0.1:9092 --partition 0 --offset 10 --topic <topic_name>                                                              | 
| kafka-console-consumer | --max-messages                                                                                               | It set the maximum number of messages a consumers can consume and process at once and stops after that                       | kafka-console-consumer --bootstrap-server 127.0.0.1:9092 --topic <topic_name> --max-messages 1 --from-beginning                                                      |
| kafka-console-consumer | --consumer-property                                                                                          | It set the property of the consumer in <key>=<value> pair                                                                    | kafka-console-consumer --bootstrap-server 127.0.0.1:9092 --topic <topic_name> --consumer-property auto.commit.reset=earliest --from-beginning                        |
| kafka-consle-consumer  | --consumer.config                                                                                            | It is used to load the property file for consumer and set the consumer properties in bulk                                    | kakfa-console-consumer --bootstrap-server 127.0.0.1:9092 --consumer.config <file_path>                                                                               |
| kafka-consumer-groups  | --list                                                                                                       | It list all the consumers within the group                                                                                   | kafka-consumer-groups --bootstrap-server 127.0.0.1:9092 cons_group --list                                                                                            |
| kafka-consumer-groups  | --reset-offsets                                                                                              | It is used to reset the offset of the consumers within the group                                                             | kafka-consumer-groups --bootstrap-server 127.0.0.1:9092 --reset-offsets --group <group_name>  OR [--all-groups] --topic <topic_name> OR [--all-topics] --to-earliest |
| kafka-configs          | --config                                                                                                     | It is used to set the topic level config by passing property value as key and value pair                                     | kafka-configs --bootstrap-server 127.0.0.1:9092 --entity-type topics --entity-name <topic_name> --alter --add-config retention.ms=86400000                           |
| kafka-configs          | --entity-type [topics, brokers, users, client]                                                               | Target resource type whose configuration needs to be investigated / modified                                                 | kafka-configs --bootstrap-server 127.0.0.1:9092 --entity-type topics --entity-name <topic_name>  --describe                                                          |
| kafka-configs          | --entity-value [name of the topic]                                                                           | Target resource name whose configuration needs to be described or altered                                                    | kafka-configs --bootstrap-server 127.0.0.1:9092 --entity-type topics --entity-name <topic_name> --describe / --alter [ --delete-config / --add-config]               |
| kafka-configs          | --describe                                                                                                   | Describing the config details for the entity type and entity value                                                           | kafka-configs --bootstrap-server 127.0.0.1:9092 --entity-type topics --entity-value <topic_name> --describe                                                          |
| kafka-configs          | --alter                                                                                                      | Altering the config details                                                                                                  | kafka-configs --bootstrap-server 127.0.0.1:9092 --entity-type topics --entity-value <topic_name> --alter --add-config <key:value> pair                               |

**Producer Configurations**

| Config Type                       | Property                        | Description                                                                                                                                    |
|-----------------------------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------| 
| Connection and Serialization      | bootstrap.servers               | Comma-seperated values of brokers / clusters, broker_1:port_1, broker_2:port_2                                                                 |
| Connection and Serialization      | key.serializer                  | key.serializer=org.apache.kafka.common.serialization.StringSerializer                                                                          |
| Connection and Serialization      | value.serializer                | value.serializer=org.apache.kafka.common.serialization.StringSerializer                                                                        |
| Ordering and Transactions         | acks                            | acks=-1 (for all in-sync replication), acks=1 (Only for Leader), acks=0(fire and forget)                                                       |
| Ordering and Transactions         | enable.idempotence              | Set to True to make sure that the idempotency is maintained **(requires acks=all , retires > 0 and max.inflight.request.per.connection <= 5)** |
| Ordering and Transactions         | transactional.id                | It enables atomic write with enable.idempotence=True                                                                                           | 
| Ordering and Transactions         | transaction.timeout.ms          | Maximum time in milliseconds that coordinator can wait for the messages to be commited before rolling back the transaction                     | 
| Batch, Compression and Throughput | batch.size                      | Maximum byte size 16KB for a single record per batch partition                                                                                 |
| Batch, Compression and Throughput | linger.ms                       | Delay in milliseconds to accomodate the more records to accumulate in a batch                                                                  |
| Retires and Timeouts              | delivery.timeout.ms(2 minutes)  | Total time of the producer to produce the message and receive acknoledgement                                                                   | 
| Retries and Timeouts              | request.timeout.ms (30 seconds) | Total time the client waits before retrying the request assuming failure                                                                       |
| Retries and Timeouts              | retries                         | Maximum number of retries relies on delivery.timeout.ms                                                                                        | 
| Retries and Timeouts              | retry.backoff.ms (100 ms)       | Initial wait time before making another retry                                                                                                  |
| Retries and Timouts               | max.block.ms    (60000 ms)      | Maximum time in milliseconds blocks in case the clister is unavailable                                                                         | 
| Security Protocol                 | security.protocol               | PLAINTEXT, SSL, SASL_PLAINTEXT, SASL_SSL                                                                                                       | 
| Security Protocol                 | sasl.mechanism                  | PLAIN, SCRAM-SHA-256                                                                                                                           | 

**Consumer Configuration**

| Config Type                        | Property                           | Description                                                                                                                        | 
|------------------------------------|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------| 
| Connection & Deserialization       | bootstrap.servers                  | Comma-seperated values of broker / cluster , broker_1:port_1, broker_2:port_2                                                      |
| Connection & Deserialization       | group.id                           | Unique id that groups all the consumers under one group irrespective of the topic it is consuming                                  | 
| Connection & Deserialization       | key.deserializer                   | org.apache.kafka.common.deserializer.StringDeserializer                                                                            |
| Connection & Deserialization       | value.deserializer                 | org.apache.kafka.common.deserializer.StringDeserializer                                                                            |
| Offset management & Delivery       | auto.offset.reset (earlier/latest) | Earlier read from the oldest available offset and latest reads from the latest offset arriving                                     |
| Offset management & Delivery       | enable.auto.commit                 | When `True` automatically commit the message in the background, or set to False, for manual commit                                 | 
| Offset management & Delivery       | auto.commit.interval.ms            | Interval in milliseconds for waiting for the auto-commit the messages in background, give that enable.auto.commit is set to `True` |
| Polling, Fetch size and throughput | max.poll.records                   | Maximum Records polled in a single poll() call (500 by default in java)                                                            | 
| Heartbeats, Session timeouts       | session.timout.ms                  | Maximum time the broker waits without heartbeats                                                                                   | 
| Heartbeats, Session timeouts       | max.poll.interval.ms               | Maximum time allowed between consecutive polls                                                                                     |

**Topic Configuration** 

| Config Type | Property | Description | 
| ---- | ---- | ---- | 
| Retention & Cleanup Policy | retention.ms | Maximum time in milliseconds that the Kafka broker / cluster retains messages (default is 7 days) |

### Kafak using Python

**Admin Operations**

```python
from confluent_kafka import TopicCollection
from confluent_kafka.admin import AdminClient, NewTopic, ConfigResource, ResourceType

config = {"bootstrap.servers":'127.0.0.1:9092'}
admin = AdminClient(config)

def create_topic(topic_name):
    topics = admin.list_topics()
    for topic in topics.topics.keys():
        print(topic)
        if topic == topic_name:
            print('Topic Already Created')
            return None
    return admin.create_topics([NewTopic(
        topic=topic_name,
        num_partitions=1,
        replication_factor=2,
        config={"retention.ms":"86400000"}
    )])


def modify_topic(topic_name, config_dict):
    config_resource = ConfigResource(ResourceType.TOPIC,topic_name)
    for k,v in config_dict.items():
        config_resource.set_config(k,v)
    admin.alter_configs([config_resource])
    tc = TopicCollection(topic_names=[topic_name])
    print(admin.describe_topics(topics=tc).values().items())

topic_value = create_topic('python_kafka_topic')
#modify_topic('python_kafka_topic',{'retention.ms':'3400'})

```

**Producer**
- Create a Producer using Confluent_kafka
- Produce the message
- Flush the message to Topic

```python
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
```

**Consumer**

```python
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
```

