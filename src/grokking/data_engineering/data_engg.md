### Data Engineering Lifecycle
Data engineering lifecycle involves various processing which can be categorized into five categories:
1. Ingestion → It is a process of extracting or getting the data or streams of the data into the ecosystem that will be sent by the clients and stored and operated as a part of the data engineering lifecycle. We will focus on Kafka as a streaming platform for Ingestion of the data in our case. 
2. Transformation → It is a process of loading the data from the storage post-ingestion and applying various transformation / data cleaning steps like Joins, Pivot, etc. as per the requirement from the client. We will use pandas, Apache Spark, PySpark for transformation.
3. Visualization → Once data is transformed and loaded, it can be exposed to the client's dashboard using various visualization tools like matplotlib, plotly. 
4. Storage → There are different types of storage like Data Warehouse, Data Lake, Database (Postgres, Mongo, etc.)
5. DataOps/security and Infrastructure → We will get the high-level overview on this using AWS security options and AWS Alerts for Cost monitoring and alerting.

**Data Engineering lifecycle**
```mermaid
flowchart LR
    A[(Data Source)] --> B>Ingestion]
    B --> C>Transformation]
    C --> D>Visualization]
    D --> E>Storage]
```
**Data Warehouse** is a central data hub for reporting and analytics, it contains structured and formatted data from transactional systems. 
It contains different layers where the first is the Database Server Layers (Group of databases) to store the data and data servers are encapsulated with OLAP (Online analytical processing), also known as **cube** which is a multidimensional database structure to answer complex business questions. The top layer is the Client's Dashboard for the data visualization and analysis.
Data Marts is the subdivision of the Data warehouse where the data specific to any business or line of business will be lying under the single datamart. Finally, all the data marts will be combined to feed into the data warehouse
```mermaid
flowchart LR
    A[(Source)] --> |ETL| B[(Data Warehouse)]
    B --> C[(Data Mart - CIB)]
    B --> D[(Data Mart - CCB)]
    B --> E[(Data Mart - AWM)]
    B --> F[(Data Mart - OSS)]
    C --> G[(OLAP Cube - CIB)]
    D --> H[(OLAP Cube - CCB)]
    E --> I[(OLAP Cube - AWM)]
    F --> J[(OLAP Cube - AWM)]
    G --> K[Analytics]
    H --> K
    I --> K
    J --> K
    
```

**Data Lake** is another type of central data hub where rather than just storing the structured data as compared to the data warehouse, it stores any type of data at any scale. There are many Cloud-based data lakes like AWS Redshift, Azure, etc.
```mermaid
flowchart TD
    A[Video] --> B((OLAP Data Lake))
    C[File] --> B
    D[Media] --> B
    E[RDBMS] --> B
    F[IoT] --> B
```
**Databases** is the commonly refer to OLTP (Online Transactional protocol) storage type well suited to the transactional data like financial transactions, booking dashboard, etc., where latency should be less, and it should be performant. For example → Postgres, MySQL, Redis, SQLite. 
```mermaid
flowchart LR
    A[Finance Transactions] --> B((OLTP Database))
    C[Booking Dashboard] --> B
    D[Reservation Portal] --> B
```
**Data Mesh** is the Data Warehouse with distributed data ownership allowing teams to own the entire lifecycle management of their data; however, the data engineering team will still be responsible for providing the infrastructure, governance without owning the domain-related business.


### Cloud Services Model
There are three main Cloud Services models:
1. IaaS → Infrastructure as a Service is a provider that manages the hosting and backed servers so that companies need not manage their own on-site datacenters.
2. PasS → Platform as a Service is a provider that manages the infra and on-prem servers additionally they provide the software and runtime tools that are required by the developers to write the code without letting them manage the underlying software for development. 
3. SaaS → Software as a Service is a provider or offering of a product from the provider where the users can use it without writing any code.

### Data Ingestion
**Batch Ingestion** is the first process of ingestion where it loads the data from the assorted sources and feeds the data into the centralized source. In Batch Ingestion the data from the source system is loaded in bulk and ingested into the centralized source, and that is considered as a single batch. There are two types of batch ingestion:

1. Time-based batch ingestion → Process data in the fixed time interval (~4 hours), it loads the data in bulk at the regular interval of 4 hours and inserts into the centralized system, downside of this is the data is not real time processing, but it is made available in every 4 hours of time interval.
2. Size-based batch ingestion → Process the data in the fixed size or setting cap over the size so that the fixed size set of the data is loaded from the source irrespective of the larger size only that chunk of data from the source is getting processed at a time. It is mostly supporting near-real-time data.

Processing of the data also has two different types of the data capturing methods:

1. Full-load Snapshot → Where the Ingestion pipeline will take the complete snapshot of the data while extracting from the source and inserting into the centralized system, benefits are that in case any of the batches are missed, it will refresh in the next batch as it is taking a full load of snapshot.
2. Incremental Load → Is the Ingestion where the data is loaded that is changed from the previous batch, the downside is if the previous batch is missed and data got updated, then that update will be missed in the Data warehouse.

**Stream Ingestion** As opposed to batch Ingestion, where the data is loaded in the batches, stream ingestion can load the data as soon as the data is available at the source, it is mostly real time. Major Streaming platform is Apache Kafka, where the data is delivered **At most once**, **At Least once** and **Exactly once**.
**At most once** means the data should be delivered zero or at most one times. **At least once** means the data will be delivered one or more than one times making sure that the data is not missed, and **exactly once** means the data should be delivered only one time and there is no duplicate processing of the data while streaming.

**Failure Messages** In the case of both Batch Ingestion and Stream Ingestion, there are chances that the data processing can be failed during ingestion due to many reasons like a target system is not ready, queue is full, message size exceeds, message TTL expired, a message can't be processed due to format issues or faulty records. Batch processing is completely atomic in nature, which means the batch records are inserted in full or nothing, it will never be a case that a partial batch of records is inserted, therefore, to handle some business / infra failure scenario, we implemnet dead-letter queue where the faulty records are inserted for analysis and can be re-processed later. (In some cases like ttl, timeout, queue is full.)

**Push and Pull**
While looking at the ingestion at the network communication perspective, there are two types of ingestion, when the source system is sending data to the data warehouse, then it is a push mechanism, but when the warehouse pulls the data from the source system, it is known as a pull mechanism.
There are different types of a network communication model:

1. Websocket → Where there is a bidirectional connection is established between the client and server so that as soon as the network packets are available in client or server, the data can be sent over the network, it is mainly used for messaging apps.
2. HTTP POST or PUT → Unlike web-socket, where the connection is bidirectional and the connection is always active between the client and the server until one of the party drops, and it is always available and process the data in real time, so that if client or server is ready to send the data can be transmitted quickly to each other end, whereas in HHTP is uni-directional which means the connection is active from only one side and is more relevant for Push mechanism where the client needs to send the data to the Destination.

Pull mechanism is when the destination or target extracts the data from the Source (HTTP GET/ kafka), where the information is stored in the source system and a target system is polling the information periodically. 

### Ingestion Methods
There are different methods through which the data will be available to the target system:
- SFTP (Secure file transfer protocol), where the file is made available by the clients to a temp location and the file is retrieved/ downloaded periodically from that temp location and processes it to insert into centralized storage. 
- API where the data is fetched using HTTP GET by the target system (pull) or data is sent by the source system using HTTP POST / PUT (Push) to the target system and a target system processes the payload and responds to the Server.
- Streaming API where the data is sent by the source system over a streaming platform like kafka and the Target system at the consumer end will consume the data by regular polling and processing at its end.
- CDC, Change data capture is the process of ingesting changes from the source database it provides real-time or near real time data movement by continuous database event occurs. There are two types of CDC capturing:
  - Time-based, where there is a key column for capturing the time of each row `update_timestamp` and every update on row should update the `update_timestamp` column for that row, so that a target system pools at the regular interval and check the maximum `update_timestamp` from target and get all the records that are greater than source's `update_timestamp`. (source `update_timestamp` > target(max(`update_timestamp`))).
  - Trigger-based, where trigger is created at the source for `INSERT, `UPDATE` or `DELETE` and on each trigger the changelog table is updated which propagates the changes to the target system instantly.

```sql
-- create an audit table
CREATE SCHEMA audit;
CREATE TABLE audit.logged_actions (
    op CHAR(1) NOT NULL,
    stamp TIMESTAMP NOT NULL,
    user_id CHAR(20) NOT NULL,
    first_name VARCHAR(20),
    last_name VARCHAR(20),
    salary INT
);

-- create source table
DROP TABLE IF EXISTS employees;
CREATE TABLE employees(
   first_name VARCHAR(40) NOT NULL,
   last_name VARCHAR(40) NOT NULL,
   salary INT
);

-- create function 
CREATE OR REPLACE FUNCTION audit_employee_change() RETURNS TRIGGER AS $employee_audit$
BEGIN
    IF (TG_OP = 'DELETE' ) THEN INSERT INTO audit.logged_actions SELECT 'D', now(), user, OLD.*;
    ELSIF (TG_OP = 'UPDATE') THEN INSERT INTO audit.logged_actions SELECT 'U', now(), user, NEW.*;
    ELSIF (TG_OP = 'INSERT') THEN INSERT INTO audit.logged_actions SELECT 'I', now(), user, NEW.*;
    END IF;
    RETURN NULL;
END;
$employee_audit$
LANGUAGE plpgsql;

-- create trigger using the function
CREATE TRIGGER employee_audit_trigger AFTER INSERT OR UPDATE OR DELETE ON employees
FOR EACH ROW EXECUTE PROCEDURE audit_employee_change();
```
- Log-Based is similar to the CDC log table separately it will write the changes in the transaction logs from where the CDC will detect changes and write to the target system.
- Apache Kafka where the Source system will act as a producer and creates a sending the data over the kafka topic, and a target system will contineously listening and polling the data from the Kafka Topic and process and store the data to the target centralized storage.

**Apache Spark** 
It is a transformation layer during ingestion of the data from Source to a Target system. There are the below few compoenents of the Apache Spark:
- **Driver Program**: It calls the user code and creates a Spark Context, It contains a driver program that contains DAG Scheduler, task scheduler, backend scheduler and block manager. All of these are responsible for converting user code into an executable task.
- **Cluster manager**: It manages the job execution.
- **Worker Node**: It processes the task, sometimes the data will be cached in the worker node, when the task is completed, it will be returned to the SparkContext.

```mermaid
flowchart LR
    A[Driver Program] <--> B[Cluster Program]
    B <--> C[Worker Node A]
    B <--> D[Worker Node B]
```
### Data Modeling
The process of converting a business requirement into a visual representation of the data and relationship among the data points is known as data modeling. 
- **Conceptual data model** is defined as the modeling process that starts with high-level abstraction. A typical way to visualize a conceptual model is through ER diagrams.
- **Defining a business process** in terms of data modeling is to define the key entities in the business use-case. For example, in an account-opening platform we need an Account, Customer, Transaction entity to carry out a basic transaction.
- **Logical/Physical Data Models** is more granular level of details where entities are defined with the details of attributes like for Account entity we need `account_id`, `fk_customer_id`, `account_type`, `balance`, for Customer we have `customer_id`,`customer_name`,`age`,`location` and `kyc_status`, Transaction entiy contains `transaction_id`, `account_from`, `account_to`, `date_of_timestamp`, `amount_transfer`.
  - It contains **Primary Key** and **Foreign Key** details, data types and so on.
- **Granularity** refers to the level of detail at which the data is stored in a single table, lower the granularity may lead to the duplication of the certain records and capture too much information to the single table.
- **Normalization** is a database design technique used to remove the data redundancy within the relational database. This is accompanied by decomposing the large table into smaller logical units. 
  - **1NF (1st Normal Form)** → Each table cell should contain a single value and each record must be unique.
  - **2NF (2nd Normal Form)** → Be in 1NF, Each non-key attribute should be fully dependent on the key attributes. For example → Adding Customer Name in the Order Table (order_id, customer_id) voilates the 2NF as `customer_name` is non-key attributes and can be determined by `customer_id` only, thus showing the partial dependency.
  - **3NF (3rd Normal Form)** → Be in 2NF, each of the non-key attributes should be determined to use key attributes (primary key or composite key) and should not be determined by any other non-key. (No Transitive Dependency)

**Dimensional Modeling**
In every organization, information serves two main purposes – Operational System and Analytical System. Operational systems in 3NF and involve main business operations like taking orders, handling transactions, resolving customer's ticket, etc., where the data is generated continuously in real time as business proceeds. Operational databases are OLTP (Online Transaction processing) whose main task is to keep the latest records for each key attribute and provide realtime and low latency to the users. While operational databases are performant they are not best suited for analytical data as these can become complex when comes to business decision-making and analysis, therefore, we use Analytical database which is a OLAP (Online analytical processing) databases which contains the data that is not always normalized rather keeping the result of JOINs and other aggregation into one table for quick analysis of the data specific to a business.

While discussing OLAP database strategy, Kimball's dimensions are really popular with another name as STAR schema, as its name suggests it involves a star-like structure centered with FACT table and surrounded with DIMENSIONAL table.
```mermaid
    flowchart TD
        A1[Dimensional table] ---- Center((FACT))
        A2[Dimensional table] ---- Center
        A3[Dimensional table] ---- Center
        Center ---- A4[Dimensional table]
        Center ---- A5[Dimensional table]
        Center ---- A6[Dimensional table]
```
FACT table contains the key information like the primary key of the dimensional tables like Sales Tables, Transactions Tables, Product Tables, etc.
```sql
FACT
    - PRODUCT_ID
    - SALES_ID
    - ORDER_ID
    - TRANSACTION_ID
    
DIMENSIONAL TABLE (SALES)
    - SALES_ID
    - CUSTOMER_ID
    - VENDOR_ID
    - STORE_LOC
    - CUSTOMER_ADDRESS

DIMENSIONAL TABLE (PRODUCT)
    - PRODUCT_ID
    - PRODUCT_NAME
    - DESCRIPTION
    - EXPIRY_DATE
    - MFG_DATE
    - CATEGORY

DIMENSIONAL TABLE (ORDER)
    - ORDER_ID
    - PRODUCT_ID
    - PRODUCT_NAME
    - ORDER_DATE
    - CUSTOMER_ID
    - CUSTOMER_DELIVERY_ADDRESS
```
As we can see, the FACT table contains the primary key information of all the dimensional tables, whereas the dimensional table mostly contains the details and can scale horizontally if the number of columns increases. 

### Data Quality
Data Quality can be measured in terms of data correctness, accuracy, freshness breaking schema changes, duplicate data. Data Quality can be validated in terms of:

1. **Business Dimensions** → In terms of business dimensions, data quality can be validated like allowable values of a column, maximum or minimum length of the values in the column, correct column name, correct column description, any specific pattern like special characters, symbols (dollars, INR), etc.
2. **Technical Dimensions** → In terms of technical dimensions, data quality can be validated in terms of structure and accessibility of the table and its values; it is subdivided into five major areas:
   - Availability → Data is highly dreadily available for the authorized users.
   - Freshness → Most up-to-date information for all the readers reading the data from the table.
   - Uniqueness → The uniqueness of the records or assets that has to be the same for all the readers.
   - Completeness → All the data points related to the assets should be available in the relevant table.
   - Schema Validate → Breaking Schema change has to be handled, and any change in the data should prevent it from breaking the schema, it has to be handled and validated properly before applying the changes to the table.
### Avro Schema Validation 
Serialization is a technique of translating the object into a format that can easily be stored, transported and reconstructed later. For example → Text content of the file can be converted to binary format and later reconstructed back to text format at the server's end, the process of reconstructing the original format of the data from the serialized object is known as deserialization.
Avro Schema extension is `.avsc`, and data file is `.avro` and it contains the schema definition along with the user's data in the format, therefore serializing the data along with the scheam and later when deserialized the schema and data can be validated at the deserializer's end.

**orders.avsc**
```json
{
  "type": "record",
  "name": "Order",
  "namespace": "com.example.ecommerce",
  "doc": "Schema representing a customer purchase order",
  "fields": [
    {
      "name": "order_id",
      "type": "string"
    },
    {
      "name": "customer_id",
      "type": "long"
    },
    {
      "name": "order_timestamp",
      "type": {
        "type": "long",
        "logicalType": "timestamp-millis"
      }
    },
    {
      "name": "status",
      "type": {
        "type": "enum",
        "name": "OrderStatus",
        "symbols": ["PENDING", "PAID", "SHIPPED", "DELIVERED", "CANCELLED"]
      },
      "default": "PENDING"
    },
    {
      "name": "total_amount",
      "type": "double"
    },
    {
      "name": "discount_code",
      "type": ["null", "string"],
      "default": null
    },
    {
      "name": "items",
      "type": {
        "type": "array",
        "items": {
          "type": "record",
          "name": "OrderItem",
          "fields": [
            { "name": "sku", "type": "string" },
            { "name": "quantity", "type": "int" },
            { "name": "unit_price", "type": "double" }
          ]
        }
      }
    }
  ]
}
```
**order_records.avro**
```json
[
  {
    "order_id": "ORD-2026-8841",
    "customer_id": 10492,
    "order_timestamp": 1797402180000,
    "status": "PAID",
    "total_amount": 149.98,
    "discount_code": "WELCOME10",
    "items": [
      {
        "sku": "KB-MECH-01",
        "quantity": 1,
        "unit_price": 119.99
      },
      {
        "sku": "MS-PAD-XL",
        "quantity": 1,
        "unit_price": 29.99
      }
    ]
  },
  {
    "order_id": "ORD-2026-8842",
    "customer_id": 10510,
    "order_timestamp": 1797405780000,
    "status": "PENDING",
    "total_amount": 45.00,
    "discount_code": null,
    "items": [
      {
        "sku": "USB-C-HUB",
        "quantity": 1,
        "unit_price": 45.00
      }
    ]
  }
]

```