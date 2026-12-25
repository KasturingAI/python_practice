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

**Starting a Kafka Cluster**
```shell
brew services start kafka
```
**Listing the topics**
```shell
kafka-topics --bootstrap-server 127.0.0.1:9092 --list
kafka-topics --bootstrap-server 127.0.0.1:9092 --create --partitions 2 --replication-factor 1 --topic bank.transfer 
```
**Consumer Topic Readiness**
```shell
kafka-console-consumer --bootstrap-server 127.0.0.1:9092 --topic bank.transfer
```

**Producer Topic Readiness**
```shell
kafka-console-producer --bootstrap-server 127.0.0.1:9092 --topic bank.transfer
```

### kafka Python Client 
***Common Configurations**

| Property | Default | Purpose | Example                         |
|---- | ---- | ----- |---------------------------------|
| bootstrap.servers | (Required) | Used to discover the cluster | 127.0.0.1:9092 / broker_ip:port |
| client.id | 

**Kafka Producer**

**Kafka Consumer**

### kafka Java Client
***Common Configurations**

**Kafka Producer**

**Kafka Consumer**

### Kafka Spring 
***Common Configurations**

**Kafka Producer**

**Kafka Consumer**
