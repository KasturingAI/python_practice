## System Designing Components
<details>
<summary>Common must have in all system design questions</summary>

- **Authentication & Authorization** → Build a common 2-5-minute authentication system that can be commonly used for all the system design questions.
- **Monitoring** → Build a common 2-5-minute monitoring application or use any AWS-based monitoring for common use.
- **Relational Database** → Learn PostgreSQL as a common relational DB and Mongo for no-schama DB.
- **Key-value store / Cache** → Redis Cache
- **Queue / Log** → Kafka 
- **Object Store and CDN** → AWS S3, Cloudfront
- **Search Index** -> Elasticsearch
- **Transactional Outbox Pattern (CDC)** → Change data capture during dual-write operation.
- **Idempotency** → Duplicate request should not change the state of the data more than once, i.e., no double spending.
- **Models as Components** → How to use models as a component integrated as a pluggable feature or component in a system.
- **Tokens and Context windows** → How to optimize tokens and use context windows in any system design question.
- **Embeddings & Retrievals / RAG / Agents** → How to get the data and store in a vector DB (Ingestion Flow). Post-Ingestion how the retrieval process can be desinged or integrated and how the data can be used in the system as plugabble interface (Extraction)

<details>
<summary>
Building Blocks
</summary>

- Authentication system
- DNS
- Load Balancer
- Databases
- Key-value store
- Content Delivery Network (CDN)
- Sequencer
- Monitoring (Client side, Server Side)
- Distributed Cache
- Distributed Messaging Queue
- Pub-sub system
- Rate Limiter
- Blob store
- Distributed Search
- Distributed task scheduler
- Shared Counters
- AI Building blocks
</details>
<details>
<summary>Non-Functional Requirement</summary>

- Availability → Availability is a metric that calculates the percentage of time the system was operational under normal conditions. It is measured in terms of 9s.
                    A = ((Total time) - (Time when Service was down) / Total time) * 100
- Scalability → Scalability is a measure of the system to scale the volume of requests by the concurrent users without disrupting the latency, resialency, and availability of the system. There are two types of scalability measures:
  - Vertical Scalability (Scale Up) → increasing the capacity of the resources like increasing RAM size, CPU size, Storage, etc.
  - Horizontal Scalability (Scale Out) → Increasing the higher number of servers with the same or consistent size to distribute the workloads.

There are different types of scalability techniques, for example - Load Balancing, Caching or CDN, Data replication or sharding, Microservice architecture. 

- Maintainability → It is a measure of system operational time and how the system can be kept up and running under a distributed architecture during maintainance to avoid down-time.

</details>
<details>
<summary>BOTEC / Estimates</summary>

| Parameter                      | Type       | Formulae                                          | BOTEC                                                 | 
|--------------------------------|------------|---------------------------------------------------|-------------------------------------------------------|
| Registered Users (RU)          | Assumption |                                                   | 10 million                                            |
| Daily Active Users (DAU)       | Assumption |                                                   | 1 million                                             |
| Request Per Active Users (RAU) | Assumption |                                                   | 20                                                    |
| Request Per Second (RPS)       | Derived    | RPS = (DAU X RAU) / 24 * 60 * 60                  | (1 million X 20 )/ 24 * 60 * 60 ~ 231 RPS             |
| Peak RPS                       | Derived    | 10 times RPS                                      | 10 X 231 ~ 2310 RPS                                   |
| Storage (Server)               | Assumption | 64 Cores, 256 GB RAM                              | ~$4 per hour                                          |
| Storage DB                     | Assumption | Plain rows (~2KB), Image 200 KB, Video - 3 MB     | Initial Storage = 10 million X 2 KB Plain text = 2 GB |
| Storage Growth                 | Assumption | 20 requests per user and total of 1 million users | (20 X 1 X 2KB) = 4 GB                                 |





</details>

</details>
<details>
<summary>Sequence of system design questions Practice</summary>

| Pattern                  | Description                                                                                                           | Problem Statement                                                                                                                                             | 
|--------------------------|-----------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Scaling reads            | Serving more number of reads than writes using Cache                                                                  | [Tiny URL](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-tinyurl)                                                       |
| Scaling reads            | Serving more number of reads than writes using Cache                                                                  | [Type ahead](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-the-typeahead-suggestion-system)                             |
| Scaling reads            | Serving more number of reads than writes using Cache                                                                  | [Quora](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-quora)                                                            |
| Scaling Writes           | Absoring a constant stream of writes with partitioning, batching etc                                                  | [Metrics monitoring and alerting](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-metrics-monitoring-and-alerting-system) |
| Scaling Writes           | Absoring a constant stream of writes with partitioning, batching etc                                                  | [Shared Counter](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-the-sharded-counters)                                    |
| Fan-Out                  | Delivering one event to many recepients by pushing it at write time and assembling during read-time (Broadcasting)    | [Newsfeed](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-newsfeed-system)                                               |
| Fan-Out                  | Delivering one event to many recepients by pushing it at write time and assembling during read-time (Broadcasting)    | [Twitter](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-twitter)                                                        |
| Fan-Out                  | Delivering one event to many recepients by pushing it at write time and assembling during read-time (Broadcasting)    | [Instagram](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-instagram)                                                    |
| Real-time updates        | Keeping consistent connection active and delivering order or both can be consumer or producer                         | [WhatsApp](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-whatsapp)                                                      |
| Real-time updates        | Keeping consistent connection active and delivering order or both can be consumer or producer                         | [Google-Docs](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-google-docs)                                                |
| Real-time updates        | Keeping consistent connection active and delivering order or both can be consumer or producer                         | [Uber](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-uber)                                                              |
| Contention & Correctness | Concurrent Request for same Resource and handle those requests without double spending and by maintaining idempotency | [Payment](https://www.educative.io/courses/grokking-the-system-design-interview/introduction-to-the-payment-system)                                           |
| Contention & Correctness | Concurrent Request for same Resource and handle those requests without double spending and by maintaining idempotency | [Google-Calender](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-google-calendar)                                        |
| Async & Long Running     | Jobs that take minutes to hours, should be running in back-ground and should survive re-tries and crashes             | [Youtube](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-youtube)                                                        |
| Async & Long Running     | Jobs that take minutes to hours, should be running in back-ground and should survive re-tries and crashes             | [Web-Crawler](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-web-crawler)                                                |
| Async & Long Running     | Jobs that take minutes to hours, should be running in back-ground and should survive re-tries and crashes             | [Code Development System](https://www.educative.io/courses/grokking-the-system-design-interview/introduction-to-code-deployment-system)                       |
| Location based Search    | Location or finding near-by things with geospatial index especially for the things that are moving                    | [Google-Map](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-google-maps)                                                 |
| AI & LLM Systems         | Retrieval, Model Serving, Evaluation and cost per request                                                             | [ChatGPT](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-chatgpt-system)                                                 |
| AI & LLM Systems         | Retrieval, Model Serving, Evaluation and cost per request                                                             | [LLM-Powered Custom Bots](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-llm-powered-customer-support-bot)               |
| AI & LLM Systems         | Retrieval, Model Serving, Evaluation and cost per request                                                             | [AI-powered Code Assistance](https://www.educative.io/courses/grokking-the-system-design-interview/system-design-ai-powered-code-assistant)                   |

</details>
<details>
<summary>System Design Interview format</summary>

| Metric          | Description                                                                                                            | Time       |
|-----------------|------------------------------------------------------------------------------------------------------------------------|------------|
| Scope           | Write Functional Requirements as "Users can...", non-functional requirement with "p99...".                             | 5 minutes  |
| APIs and Data   | List the core entities nouns (User, Notification, DeliveryAttempt) and create a rough sketch of 2-3 APIs that matters. | 10 minutes |
| Baseline design | Walk through real-request listed above one by one and if required write the code snippet and point the core-algorithm. | 10 minutes |
| Deep Dives      | Highlight few Risk (Concurrency, Over Spending, Double booking etc and show how you can resolve that)                  | 20 minutes | 
| Clousre         | Explain by highlighting the points of NFR, BOTEC and any follow-up questions                                           | 10 minutes |
 
### API and Data
API Structure is important as it will explain what the flow looks like and what needs to be expected from the API result

| Type | API        | Header Parameters         | Request Body                                                                      | Response Code      | Response Payload                                                                                         |
|------|------------|---------------------------|-----------------------------------------------------------------------------------|--------------------|----------------------------------------------------------------------------------------------------------|
| POST | /onboard   | NA                        | ```json{"user_name": "John", "mail_id":"john@email.com", "password":"XXXXXXX"}``` | 200 (User-created) | ```json{"user_id":"jhon123"} ```                                                                         |
| GET  | /statement | {account_id}/{pagination} |                                                                                   | 200                | ```json[{"transaction_id":"12345","debit":"0.00","credit":"200.00","transaction_date":"20-Nov-2026"}]``` |
</details>
<details>
<summary>Interviewer Expectation</summary>
System design interview is an open-ended conversation between interviewer and the candidate, there is not correct answer or specific question for a system design interview, rather you focus on the building blocks that will be required for that specific question and format that needs to be followed strictly to cover any type of system design interview question.

- **Problem Framing** → Start with the short list of functionality or requirements you will cover during an interview. 
- **Technical Judgment** → Keep each of the components only for the reason you can name it.
- **Depth** → Go to the riskiest part such as concurrency, consistency, recovery from failure. 
- **Communication** → Interviewer should follow your reasoning and do you adjust yourself if they change the problem?
- **Trade-off** -> Learn the building blocks well enough to explain their trade-off. 
</details>
<details>
<summary>Candidate Expectation</summary>

- **Interview tenure** → Ask for the interview tenure.
- **Editor** → Does notepad / Markdown / drawing tool will be available for the interview?

</details>
<details>
<summary>Common Vocabulary</summary>

- Robustness -> Replicas
- Scalability -> Horizontal Servers
- Availability -> Multi-Zone setup
- Performance -> Caching
- Extensibility → How much extensible the system is to have a pluggable compatibility in terms of both a system plugged to an exsiting system or the current system can be plugged to another system.
- Resiliency → Auto-Recover or re-start or no single point of failure.
- FR -> Functional Requirement
- NFR -> Non-Functional Requirement 
- Back of the envelope calculation → Rough and Quick estimation 
- RPC (Remote Procedure call) is intercommunication between client and server over a distributed network.

  - **How does it work?**

    - Client makes a request with parameters which flow through a Client STUB where it gets serialized and packed as a message (marshaling).
    - Marshalled mesage will be requested to RPC runtime to send to the server.
    - Server receives the message and deserializes the required parameters from the message (unmarshalling) at server STUB.
    - Server processes the request and creates the response and again does marshaling at Server STUB and sends to the RPC runtime again to forward the response to the Client.
    - Client receives the response message and un-marshals it to show it to the client.

- Consistency Spectrum
There are two types of **Consistency** term getting used:
  - ACID Consistency → Property consistency is the consistency associated with the database which ensures that the schema rules are correctly applied to the rows of the table. for example, PK should be unique within the table is ACID consistency.
  - CAP Consistency → In a distributed network where a system has replicas, there are different levels of consistency are applied to make sure the data is consistent across all the replicas once write is completed on the primary source of the data.

    CAP Consistency is further divided into flow types:
    1. Eventual Consistency → It is the weakest consistency which ensures that all the replicas will converge to the same state of value for an asset, but time and order are not guaranteed.
    2. Casual Consistency → It preserves the order of the related events that will be replicated to all the followers (Social Media feed for a user should be in order, but the feed from multiple users order is no guarantee)
    3. Sequential Consistency → It preserves the order of the events in the order they appear for all the events; however, the data replication is not guaranteed to be instant.
    4. Strong Consistency → It preserves the order of the events and make sure all the reads from all the replication are consistent after the writing is committed to a primary source of data.

</details>