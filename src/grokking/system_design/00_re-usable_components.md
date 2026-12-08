## Re-usable Components in System Design

Below are the re-usable components and topics that is common across most of the system interview questions. These are less likely to be changed and most of the time you will be using as it is.
Plan for this document is to understand these topics in detail and in a moduler manner so that while doing any system design interview questions it can be integrated with the actual problem to complete the problem.
### Topics to be Covered:

| Status                          | Topic                          | Description                                                                                                                                                                                                                                                                                | 
|---------------------------------|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| <input type="checkbox" checked> | Estimates                      | Generic Computation logic based on a assumed figure so that expected capacity of the components can be derived and exapoined during interview                                                                                                                                              |
| <input type="checkbox" checked> | Caching                        | Generic implementation of Redish Cache (Used by many of the applications across big enterprise companies so that it can reduce the latency of the application by storing the data into the cache and reduce read and sometimes write operation on the primary DB to improve QPS            |
| <input type="checkbox" checked> | Database                       | Based on the type of schema and data needs to be stored we can decide on the type of database, generically we will take example of each type of scenario to exaplin what DB is required in which case.<br/>- PostgresSQL vs Mongo <br/>- Read Replicas<br/>- Write Replicas<br/>- Sharding |
| <input type="checkbox" checked> | Multithreading & Concurrency   | Generic implementation of how multi-threading or concurrency can be implemented in python enterprise application.<br/>- How to spin threads?<br/>- How multi-threading or synchronization will be handled within the code?                                                                 |
| <input type="checkbox" checked> | AWS Services                   | Commonly used AWS Services:<br/>- ECS<br/>- AWS Secrets<br/>- S3<br/>- Lambda <br/>- Authentication and Authorization<br/>- Streaming<br/>- CDC<br/>- API Gateways<br/>We need to cover:<br/>- Puspose of each services<br/>- How to implement them using code?                            |
| <input type="checkbox" checked> | CDN (Content Delivery Network) | Generic definition, explaination and little hands-on so that it can be exaplined well during interview.                                                                                                                                                                                    |
| <input type="checkbox" checked> | Idempotency                    | Explain what is idempotency and how to implement it with an example                                                                                                                                                                                                                        |
| <input type="checkbox" checked> | Non-Functional Requirements    | In most of the system design questions, non-functional requirement remains same based on the estimates you have give, as we are assuming the fixed estimates for most of the questions, therefore it also remains same                                                                     |
| <input type="checkbox" checked>        | Kafka                          | What is kafka? <br/>What are the important topics that needs to be conver in Kafka to explain during interview?<br/>How to implement Kafka?                                                                                                                                                | 

### Estimates: 
This is the generic computation estimates that can be re-used across all the system design questions, it is not only about numbers, but it will also cover the formulae to derive other parameters based on the esimated users.

| Parameter                           | Type                                                                              | Formulae                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Value                                                                                                                                                                                                                    |
|-------------------------------------|-----------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Registered Users (RU)               | Assumption                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 10 million                                                                                                                                                                                                               |
| Daily Active User (DAU)             | Derived                                                                           | 10% of RU                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 1 million                                                                                                                                                                                                                |
| Request per active user (RAU) daily | Assumption                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 20 request per user/day                                                                                                                                                                                                  |
| Request per second (RPS)            | Derived                                                                           | (DAU X RAU) / 24 * 60 * 60)                                                                                                                                                                                                                                                                                                                                                                                                                                              | 231 RPS                                                                                                                                                                                                                  |
| Peak Request per seconds            | Assumption                                                                        | 10X RPS                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 2310 RPS peak assumption                                                                                                                                                                                                 |
| Latency                             | Assumption (Assuming a pay-rate expires in most of the application by 60 seconds) |                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 60,000 ms                                                                                                                                                                                                                |
| Latency Success rate                | Assumption                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | p95 of Latency target (95% of request meets Latency threshold)                                                                                                                                                           |
| Required Throughput (RT)            | Assumption                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 231 RPS                                                                                                                                                                                                                  |
| End-points                          | Based on the number of functional feature implementation                          | X (assuming~2)                                                                                                                                                                                                                                                                                                                                                                                                                                                           | X (2)                                                                                                                                                                                                                    |
| Queries per end-point (QPE)         | Assumption                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | for first - 3 query and for second endpoint we have 1 query                                                                                                                                                              | 
| Queries per second (QPS)            | Derived                                                                           | RPS X summation(weight * QPE)                                                                                                                                                                                                                                                                                                                                                                                                                                            | 231 X (90% of TD + 10 % of RD) = 231 X (0.9 X 3 + 0.1 X 1) ~ 647 QPS                                                                                                                                                     |
| Record Size                         | Assumption                                                                        |                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 1-2 KB for Reference data (RD) and 2-4 KB for tranactional data (TD)                                                                                                                                                     |
| Initial Reference data Storage      | Derived                                                                           | Record Size (KB) X RU                                                                                                                                                                                                                                                                                                                                                                                                                                                    | 1.5 Kb X 10 million ~ 15 GB                                                                                                                                                                                              |
| Daily growth rate                   | Derived                                                                           | summation(operation_weight X ((TD X DAU X RAU) X day))                                                                                                                                                                                                                                                                                                                                                                                                                   | 56 GB                                                                                                                                                                                                                    |
| Total DB Stroage                    | Derived                                                                           | (RD X RU) + summation(operation_weight X ((TD X DAU X RAU) X day)) GB                                                                                                                                                                                                                                                                                                                                                                                                    | (Avg of Storage) -  (1.5 X 10 million) + (0.1 X (1 X 1 million X 20)) + (0.9 X ((3 X 1 million X 20) X 1)) = 15 million + (2 million + 54 million) X 1 = 71 GB/day <br/>Growth rate of DB Storage would be 56 GB per day |
| Sharding & Replicase DB storage     | Assumption                                                                        | 50 % of the DB storage in earlier computation for Indexing and other operations like sharding, replicas                                                                                                                                                                                                                                                                                                                                                                  | ~ 80-85GB per day                                                                                                                                                                                                        |
| Cache budget and Saving             | Assumption                                                                        | Lets assume cost of querying DB is 0.20 dollars per million records and cost of redis cache querying is 0.0020 dollars per million records<br/><br/>DB Cost without Cache / day = DB Query Cost X (number of queries X RAU X number of request per user)<br/><br/>DB Cost with Cache (Assuming 90% cache hit) = 0.9 X (Cache Cost X number of queries X RAU X number of request per user) + 0.1 X DB Query Cost X (number of queries X RAU X number of request per user) | DB Cost without Cache = 16 dollars per day<br/><br/>DB Cost with Cache = 1.6 dollars + .2 dollars  ~ 1.8 dollars<br/><br/>Therefore savings is around 14$.                                                               |


### Cache:
During system design Cache is used where repeatedly fetching or computing the same data is expensive and reusing the stored data meets correctness guarantees.
Cache is useful when we have read-heavy application, and below stpes needs to be followed for implementing the Cahce:

```shell
brew install redis
brew services start redis
brew services stop redis
```

Redis Connection details: 
```python
from redis import Redis
client = Redis(
            host="127.0.0.1",
            port=6379,
            db=0,
            decode_responses=True
        )
```

**Read flow**
- Look up the profile using its cache key.
- On a hit, return the cached profile.
- On a miss, fetch it from the primary database.
- If found, cache it with a TTL and return it.
- If Redis is unavailable, use a bounded timeout and fall back to the database.
- If the cache writing fails, return the successfully fetched database result.

**Write flow**
- Update the profile in the primary database.
- Commit the database transaction.
- Attempt to invalidate the cache entry with a bounded timeout.
- Schedule asynchronous refresh.
- Return the response without waiting for refresh.
- The worker loads the current database profile and replaces the cache entry with a TTL.

**Caching Patterns**
1. **Cache-aside** (My application handles the miss) → Application checks the cache on a miss and reads DB and populates the cache and returns the result.
2. **Read-through** (The Cache layer handles the miss) → Cache layer loads missing data from DB automatically.
3. **Write-through** (Update both before reporting success) → Write completes after DB and Cache synchronously.
4. **Write-behind** (Accept the updates now and persist the DB later) → Cache receives the updates and DB is updated asynchronously.
5. **Write-around** (Write into DB and Cache only when read) → Write directly goes to DB without Cache update
6. **Refresh-ahead** (Reloads popular data before it expires) → Populate the Cache before expiration.

**Caching Policy**
1. **LRU – Least Recently Used** → Remove the entry that is unused for a longer time.
2. **LFU – Least Frequently Used** -> Remove the least frequently used entry.
3. **Random** → Choose the eviction key randomly.
4. **noeviction** → Don't remove entry to free space rather reject the new entry on reaching to max memory.

| Status                          | Order / ID | Priority  | Practice scenario                       | Tasks to implement or explain                                                                                                                   | Expected outcome                                                   |
|---------------------------------|------------|-----------|-----------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| <input type="checkbox" checked> | RC-01      | Essential | **Cache hit and miss**                  | • Request a customer profile twice.<br>• Load from the database on a miss.<br>• Populate Redis.                                                 | First request reads the database; the second uses Redis.           |
| <input type="checkbox" checked> | RC-02      | Essential | **Caching patterns**                    | • Compare cache-aside, read-through, write-through, write-behind, write-around, and refresh-ahead.<br>• Choose a pattern for customer profiles. | Explain data flow, ownership, latency, and failure trade-offs.     |
| <input type="checkbox" checked> | RC-03      | Essential | **TTL and expiration**                  | • Store a profile with an expiry.<br>• Read before and after expiration.<br>• Repopulate after a miss.<br>• Check whether reads extend TTL.     | Handle expiration without assuming automatic refresh.              |
| <input type="checkbox" checked> | RC-04      | Essential | **Same key across applications**        | • Make two applications overwrite the same key.<br>• Introduce application and environment prefixes.<br>• Define intentionally shared keys.     | Prevent accidental collisions and establish shared-data ownership. |
| <input type="checkbox" checked> | RC-05      | Essential | **Invalidation after database updates** | • Update a customer address.<br>• Invalidate after database commit.<br>• Reload on the next request.                                            | Explain why TTL alone does not ensure freshness.                   |
| <input type="checkbox" checked> | RC-06      | Essential | **Eviction and memory limits**          | • Compare LRU, LFU, random, and `noeviction`.<br>• Distinguish `allkeys` and `volatile` policies.<br>• Fill a memory-limited cache.             | Handle eviction before TTL and memory-related write failures.      |
| <input type="checkbox" checked> | RC-07      | Important | **Sharding and Redis Cluster**          | • Distribute keys across nodes.<br>• Explain hash slots.<br>• Examine multi-key operation restrictions.<br>• Consider node failure.             | Explain horizontal scaling and its constraints.                    |

### Database:
We will cover two types of a database:

```shell
brew install mongo-client
brew install postgres
brew services start mongo-client
brew services start postgres
```

- Postgres (Relational) 
```python
from psycopg_pool import ConnectionPool
client = ConnectionPool(
            conninfo="",
            kwargs={
                "host":"127.0.0.1",
                "port":5432,
                "dbname":"postgres",
                "user":"rohitraj",
                "password":"XXXX",
                "connect_timeout":5
            },
            min_size=1,
            max_size=1,
            timeout=10
        )
```

- Mongo (Non-Relational)
```python
from pymongo import MongoClient
MongoClient("mongodb://127.0.0.1:27017/",serverSelectionTimeoutMS=5000)
```
- **Replication** → Replication is the method of creating the copy of the data to the multiple DB servers so that one DB server (primary) can handle all the writes, and others can handle reads after copying asynchronously from the leader or primary database.
- **Sharding** → Partitioning of the DB to multiple servers so that the data is divided among those servers based on the sharding keys (0–1000) to Server 1, (1001–5000) to Server 2 and so on and sharding key will be determined by the application to go directly to the particular shard and get the data without latency.

For failover scenarios and to introduce `Read Replica`, `Write Replica` or `Sharding` should be decided on multiple factors.

- **RPO** → Acceptable Data Loss
- **RTO** → Acceptable downtime
- **Read-Replica** → If the application is read-heavy and there is an expensive load for read on primary DB post-query optimization and stilgtly stale results are acceptable then I will introduce `Read Replica` which will make few of the queries move away from primary DB.
- **Write Replica** → Based on the acceptable RPO we can decide on the replication of the data to the multiple servers post query optimisation where primary server will first handle all the write and commits, in case the primary DB is going down the replicated server DB can be replaced with the primary DB server and handles all the writes going forward or until the primary comes back to operation.

### Multithreading & Concurrency
In this section we will cover
- How to Spin a Thread using threading.Thread?
- How to create a re-usable thread pool and execute operations concurrently or synchronized manner?

```python
from threading import Thread, Lock, BoundedSemaphore, current_thread


class CustomThread(Thread):

    def __init__(self, name):
        super().__init__(name=f'Thread - {name}')
        self._lock = Lock()
        self._semaphore = BoundedSemaphore(3)

    def run(self):
        print('Thread Execution Starts reachable to all threads')
        if self._semaphore.acquire(timeout=2):
            with self._lock:
                print(f'Currently Executing thread {current_thread().name}')
        else:
            print('Quota of API count has reached limit')

if __name__ == '__main__':
    thread = CustomThread('Black Rock')
    thread.start()
```

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock, BoundedSemaphore, current_thread

class CustomVerification:

    def __init__(self, client):
        super().__init__()
        self.client = client
        self._lock = Lock()
        self._semaphore = BoundedSemaphore(3)

    def verify_client(self, client_name):
        if self._semaphore.acquire(timeout=5):
            with self._lock:
                print(f'Verifying Customer with thread {current_thread().name} for client {client_name}')
        else:
            print('Quota for Semaphore API is blocked')

if __name__ == '__main__':
    tasks = [
        CustomVerification(1001),
        CustomVerification(1002),
        CustomVerification(1003),
        CustomVerification(1004),
        CustomVerification(1005),
        CustomVerification(1006)
        
    ]

    with ThreadPoolExecutor(max_workers=3,thread_name_prefix='Client Verification_') as executor:
        futures = [
            executor.submit(task.verify_client,'KYC')
            for task in tasks
        ]
        
        for future in as_completed(futures):
            try:
                print(future.result())
            except Exception as ex:
                print(f'Exception occurred {ex}')

        
```
### Idempotency
Idempotency can be defined as a property that shows same effect for the repeated response. Suppose a user has made a bank transaction, and it got failed or committed successfully and user got a response as failed then upon user's re-try it should not be treated as a new request rather it should fetch the state of the previous request and take action appropiately. If the request was failed then system should perform the fund movement and if it was success and response to the user was failed then it should return the success response without moving the fund from account A→B.
```text

idempotency_key (Unique for each transaction)
User -> Click on re-try -> Fetch the retry method and get the idempotency key.
User -> Click on new tranaction -> Crate a new Idempotency Key and perform business operation.
```

### Non-Functional Requirement
| Parameter    | Description                                                                                                                                                |
|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Latency      | System should have low latency, i.e. system should take optimal amount of time to process a request and return appropiate response.                        |
| Atomicity    | System should must commit or rollaback the related transactions as a whole, i.e. either all or nothing.                                                    |
| Consistency  | A transaction preserves desired state, for example -> for a DB read it should read always the latest data or change on an asset from any replica or Cache. |
| Isolation    | Concurrent transactions or request should must guarantee the isolation state, it should not double spend the resources.                                    |
| Durability   | Committed request or transaction should remain committed even after the application re-starts.                                                             |
| Availability | Service should be accessible 99.99% monthly or unit of time.                                                                                               |
| Scalability  | Service should be able to scale on increasing load or traffic without much changes in the design.                                                          |
| Security     | Protection against un-authroized access                                                                                                                    |

### Kafka
Kafka fundamentals components:

- **Topic** → Topic is a set of event logs streaming through kafka.
- **Partition** → Partition is an ordered portion of topic's event log.
- **Producer** → Producer is an application component that produces the data and publish it to the Kafka Topic. It's primary role is to :
    - create the records.
    - send the records to a specific topic 
    - Handles delivery results.
- **Consumer** → Consumer is an application component that consumes the data streaming over the topic and handle the request. A consumer can read from the multiple topics and handle the events for both success and failure.
- **Replicas** → Replication of the topic's partition is known as replication factor.
- **Broker** → Broker is the Server on which Kafka runs. (It can be multiple based on the replication factor)


**Note** → Broker is a kafka server and replication factor is the copy of the partition on each broker. Suppose we have partition 3 and replication factor 3

| Partition | Broker 1 | Broker 2 | Broker 3 |
|-----------|----------|----------|----------|
| P0        | Leader   | Follower | Follower |
| P1        | Follower | Leader   | Follower |
| P2        | Follower | Follower | Leader   |

Each broker will contain the copy of the partition where actual write will happen on **Leader** and same get copied to **Follower**, in case leader goes down then follower will be replaced and start acting as leader.



#### Important Properties:
**Common Properties for both Producers and Consumers**

| Property          | Description                                                                |
|-------------------|----------------------------------------------------------------------------|
| bootstrap.servers | Initial Address of cluster on which kafka will boot-strap (127.0.0.1:9092) |
| client.id         | identifies the client in logs and metrics (Identifier)                     |

**Producer Properties**

| Property            | Description                                                                                                           |
|---------------------|-----------------------------------------------------------------------------------------------------------------------|
| acks                | Required Achnoledgement (0,1,all) - which means atleast these many replicas should ack before committing the publish  |
| enable.idempotence  | Duplicate proptection of producer retries                                                                             |
| retires             | Retry limit for delivery failure                                                                                      |
| request.timeout.ms  | Broker ack timeout for a producer request                                                                             |
| delivery.timeout.ms | Overall deadline including retries                                                                                    |
| partitioner         | Partition Selection strategy, so that hot keys should not always go to same partition (partitioner=next(cycle[0,1,2]) |
| transactional.id    |                                                                                                                       |

**Consumer Properties**

| Property                | Description                                 | 
|-------------------------|---------------------------------------------|
| group.id                | Consumer group identity                     |
| enable.auto.commit      | Automatic offset commit                     |
| auto.commit.interval.ms | Auto commit interval                        |
| max.poll.interval.ms    | Maximum permitted interval before poll call |

**Topic Properties** 

| Property       | Description                 |
|----------------|-----------------------------|
| retention.ms   | Time-based retention        |
| cleanup.policy | `delete`, `compact` or both |

```shell
brew install kafka
brew services start kafka
```



```python
from confluent_kafka.admin import AdminClient, ConfigResource, ConfigEntry, ResourceType, AlterConfigOpType


class TopicConfig:

  def __init__(self):
    # Getting Admin Client which will apply changes on Kafka Cluster for the Topic
    self.admin_client = AdminClient({
      "bootstrap.servers": "127.0.0.1:9092"
    })
    
    # Creating Topic Config
    self.topic_config = ConfigResource(
      ResourceType.TOPIC,
      "bank.topic"
    )
    
    # Updating Config for the Topic
    self.topic_config.add_incremental_config(
      ConfigEntry(
        "retention.ms",
        str(604800000),
        incremental_operation=AlterConfigOpType.SET
      )
    )
    
    # Applying the changes on the topic using Admin Client
    self.admin_client.incremental_alter_configs([self.topic_config],request_timeout=10)[self.topic_config].result()
    
    # Getting the result of updated config
    updated_config = self.admin_client.describe_configs([self.topic_config],request_timeout=10)[self.topic_config].result()
    print(updated_config['retention.ms'].value)
    

```

```python
from itertools import cycle
import json
from confluent_kafka import Producer


# Producer

class KafkaProducer:

  def __init__(self):
    self.topic = 'bank.topic'
    self.kafka_producer = Producer({
      "bootstrap.servers": "127.0.0.1:9092",
      "client.id": "banking-kafka-producer",
      "enable.idempotence": True
    })
      
  def on_delivery(self,error,message):
      if error:
        raise ValueError(f'Error while sending Kafka Message to topic {self.topic}')
        
      print(f'Message delivered to topic {message.topic()}')
      print(f'Message delivered to partition {message.partition()}')
      print(f'Message offset {message.offset}')
        

  def send(self, payload):
    # Sending payload
    partitions = cycle([0,1,2])
    self.kafka_producer.produce(
      topic=self.topic,
      value=json.dumps(payload).encode('utf-8'),
      key=f"ACCT_{payload['account_number']}",
      partition=next(partitions),
      on_delivery=self.on_delivery
    )
    
    # Handling Errors on delay or failure
    remaining = self.kafka_producer.flush(timeout=10)
    if remaining:
      print('Message is not yet delivered ')
    

if __name__ == '__main__':
    kp = KafkaProducer()
    kp.send('{"name":"Rohit Raj","age":34}')
```

```python
import json
from confluent_kafka import Consumer


class KafkaConsumer:
  def __init__(self):
    self.kafka_consumer = Consumer({
      "bootstrap.servers": "127.0.0.1:9092",
      "client.id": 'kafka-bank-consumer',
      "group.id": 'bank.consumer',
      "enable.auto.commit": True
    })

  def consume(self):
    try:
      # Start Subscription from the Topic
      self.kafka_consumer.subscribe(['bank.topic'])
      # Contineous Loop for polling messages from Kafka Topic
      while True:
        message = self.kafka_consumer.poll(timeout=10)
        # If No messages are consumed then continue
        if message is None:
          continue

        # If Messages contains error then raise an exception
        if message.error():
          raise ValueError('Exception Occured during consuming messages from topic')

        payload = json.loads(message.value().decode('utf-8'))
        print(f'Payload received {payload}')
          
        # Finally Commit the offset
        self.kafka_consumer.commit(
          message,
          asynchronous=False
        )

    except Exception as ex:
      raise ValueError(ex)
    finally:
      self.kafka_consumer.close()


```