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
**Batch Ingestion**  