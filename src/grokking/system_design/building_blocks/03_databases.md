### Databases
Database is the organized collection of data that manages the information of the application efficiently; data could be simple text or number rows, images, videos, geospatial, unstructured JSON etc. To handle different types of data, we have different types of databases.

### Types of Databases
- SQL (Relational)
- No-SQL (Non-Relational)

### Relational Database
Relational Database enforces pre-defined schema before storing the data. Data is organized into relations, composed of tuples and attributes. Each tuple has a unique key, and the key of the one tuple can be referred as a foreign key to another relation.

Important Properties of Relational Database: (ACID)
- Atomicity → All the operations are atomic units, either all the statement goes through or nothing (rollback).  
- Consistency → Database remains consistence before and after database operation, it should enforce the schema rules.
- Isolation → Concurrent transactions don't affect each other. The final state of the database should be as if the operations were executed sequentially.
- Durability → Once the transaction is commited it should survive permanently in spite of system failure or re-start.

**PostgreSQL**
**1. How to create a schema, table and attribute relation between tables?**
```postgresql
create schema if not exists NAMED_SCHEMA;

create table NAMED_SCHEMA.TABLE_1(
    primary_id numeric,
    name varchar(100),
    attribute jsonb,
    
    constraint pk_key primary key (primary_id)                                 
);
create table NAMED_SCHEMA.TABLE_2(
    secondary_id numeric,
    name varchar(100),
    attribute_json jsonb,
    constraint pk_scd_id primary key (secondary_id),
    constraint fk_primary_key foreign key (secondary_id) references NAMED_SCHEMA.TABLE_1(primary_id)
);
```
**2. How to create a re-usable pool for connecting with postgreSQL in python?**
```python
from psycopg_pool import ConnectionPool

def create_connection_pool():
    return ConnectionPool(
        conninfo="",
        kwargs={
            "host":"127.0.0.1",
            "port":5432,
            "dbname":"postgres",
            "user":"rohitraj",
            "password":"XXXXX",
            "connect_timeout":10,
            "autocommit":False
        },
        min_size=1,
        max_size=1,
        timeout=10
    )
pool = create_connection_pool()
    
def execute_select():
    
        with pool.connection() as conn:
            with conn.cursor() as cur:
                cur.execute("select primary_id, name, attribute from NAMED_SCHEMA.TABLE_1 where name = ?","John")
                print(cur.fetchone())
def execute_update():
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute('Update NAMED_SCHEMA.TABLE_1 set name = %s where primary_id = %s',('Johny',1234))
            print(cur.rowcount)
```
### Non-Relational Database
NoSQL databases are mainly used when we have non-structured or semi-structured data, and strict ACID is not required for those data, and even eventual consistency is accepted with high availability.
We use `Mongo` as non-relational DB thoughout this tutorial for any system design questions that needs noSQL DB.

**Mongo**
**1. What are the components of MongoDB?**


**2. How to create the Instance of MongoDB in python and do operations?**


***3. What is Index in MongoDB and how it helps and how to use it?**



### Cache (Redis)
Cache is mostly getting used for read-heavy application where strong consistency can be compromised over high availability. It stores the data in the form of key-value pair and can be accessed by the application to get the data rather than reading it directly from the primary source. It is mostly getting used when the data is rarely changing and little inconsistency is acceptable given that ttl (time-to-live) is set to some value where data will refresh in the cache in the given iterval of time.

**Redis**
1. **How to initialize a Redis Cache Instance in python?**
```python
from redis import Redis

def create_redis():
    return Redis(host="127.0.0.1",port=6379,db=0,username="rohitraj",password="XXXXX",decode_responses=True)

```

2. **How to set key-value in Redis Cache?**
```python
from redis import Redis

def create_redis():
    return Redis(host="127.0.0.1",port=6473,db=0,username="rohitraj",password="XXXXX",decode_responses=True)

redis_client = create_redis()
def _set(*,namespace, key, value,time_to_live):
    redis_client.set(name=f'{namespace}:{key}',value=value,ex=time_to_live)


def _get(*, namespace, key):
    redis_client.get(f'{namespace}:{key}')

```

### Vector DB


### DB Replication
Replication is referred to as maintaining the multiple copies of the data, often distributed globally, and the primary motive of Replication of the Data is to meet the following features in any system:
- Availability → Allow a system to operate despite node failures, thus increasing availability. 
- Scalability → Enables multiple nodes to serve read requests, thus improving throughput.
- Performance → Places data closure to the users thus reducing latency.

```mermaid
flowchart TD
    A["User"] --> B["Server"]
    B --> |Data Updates| C["Primary DB"]
    C <--> |Read/Write| D["Replica A"]
    C <--> |Read/Write| E["Replica B"]
    C <--> |Read/Write| F["Replica C"]
```

**Main Challenges that come with Replication: -**
- Consistency → Consistency comes with the trade-off with Performance and availability, if the system requires strong consistency, then the performance will be degraded as the replications need to be updated along with the primary source of data and a primary source of the data will wait for the acknowledgement from all the replicas confirming the data is updated. As different levels of consistency are chosen, performance will be improved.
- Replica Failure → In case of maintaining the strong consistency, if one of the replicas is failed due to network failure or fault, then the entire commit will be rolled back. 
- Synchronous and Asynchronous Replication → In Synchronous Replication, the primary source of data will wait for the acknowledgment from the other replicas before confirming that the data is updated. However, in asynchronous replication primary will not wait for the other replica's acknowledgment, rather, it will return success immediately after updating itself.

**Synchronous Replication**
```mermaid
sequenceDiagram
    participant A as Client
    participant B as Primary DB
    participant C as Replica A
    participant D as Replica B
    
    A ->> B: Write X
    B ->> B: Write Locally
    B ->> C: Write X
    B ->> D: Write X
    C ->> B: Write Complete
    D ->> B: Write Complete
    B ->> A: Write Complete
```

**Asynchronous Replication**
```mermaid
sequenceDiagram
    participant A as Client
    participant B as Primary DB
    participant C as Replica A
    participant D as Replica B

    A ->> B: Write X
    B ->> B: Write Locally
    B ->> A: Write Complete
    B ->> C: Write X
    B ->> D: Write X
    C ->> B: Write Complete
    D ->> B: Write Complete
    
```

**Data Replication Models**
There are three algorithms for data replication models: 
1. Single Leader replication 
2. Multi-leader replication
3. Peer-to-Peer replication

