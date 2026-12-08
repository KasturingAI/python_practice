### Load Balancers
A Load Balancer (LB) typically routes the incoming traffic of request from multiple clients to the pool of servers serving the same type of request. 

### Need of a Load Balancer (LB)
A LB is required to orchestrate the traffic using a pool of multiple servers so the application can server the request by maintaining:
- Availability
- Scalability
- Performance

LB is typically deployed between Client and Application server, but it can also be deployed between internal service layers

```mermaid
flowchart TD
    A["Client Request A"] --> D["Load Balancer"]
    B["Client Request B"] --> D["Load Balancer"]
    C["Client Request C"] --> D["Load Balancer"]
    D --> |REQ| E["Server 1"]
    D --> |REQ| F["Server 2"]
    D --> |REQ| G["Server 3"]
    E --> |REQ| H["Load Balancer"]
    F --> |REQ| H["Load Balancer"]
    G --> |REQ| H["Load Balancer"]
    H --> |REQ| I["App Server 1"]
    H --> |REQ| J["App Server 2"]
    H --> |REQ| K["App Server 3"]
    I --> |REQ| L["Load Balancer"]
    J --> |REQ| L["Load Balancer"]
    K --> |REQ| L["Load Balancer"]
    L --> |REQ| M["DB Server 1"]
    L --> |REQ| N["DB Server 2"]
```

### Load Balancer Algorithms:
- **Round Robin** → Request is forwarded to the servers within the pool by the LB in a repeated loop. 
- **Weighted Round Robin** → Useful when the capacity of the Servers varies (one server is 512 GB RAM and another is 256 GB RAM), then these two servers will be weighted differently and the server with greater weight will get more proportion of requests as compared to a lesser one. 
- **Least Response time** → Directing the request to the server with the least response time.
- **Least Connection** → Directing the request to the server which is having the least amount of active connection.

### Static vs. Dynamic Algorithms (Stateless and Stateful)
Algorithms like Round-Robin, Weighted Round robin works on the principal of static algorithms, as this follows a pre-defined rule where of distributing the traffic, whereas algorithms like Least Connection, The Least Response time follows a dynamic approach where it dynamically determines the state of the server and allocates the request to the server having high performance. 
Static algorithms for load-balancing use stateless load balancing approach, whereas dynamic algorithms follow stateful load balancing where the LB service maintains the routing details between a client and servers, and based on the current statistics, it decides to route the traffic to the specific server.

### Types of Load-Balancer
- **Layer 4 Load Balancers** → This operates on the Transport layer of the OSI model and ensures the request from the same client reaches to the same server in the server pool.
- **Layer 7 Load Balancer** → This operates on the application layer of an OSI model and ensures the routing of the request dynamically by inspecting HTTP header, URLs, Cookies and other data. 