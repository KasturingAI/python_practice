## Domain Name System
It is an internet service that maps human-readable domain name to machine-readable IP address.

### Components of DNS
- Name Server → The Server that takes the human-readable domain name and processes it to get the machine-readable IP address from the resource record. 
- Resource Record → A Resource record is the smallest unit of the information requested from name servers. 

### DNS Hierarchy
DNS Comprises distributed named servers, and it is parsed from **left-to-right;** there are four main parts of DNS Hierarchy:

- **DNS Resolver** → Initiates query sequence, Resolvers are typically located at the user's network. 
- **Root level name servers** → This is the entry point of the hierarchy. These servers route the request to the appropriate top-level domain (for example → .io, .com, .in).
- **Top level domain (TLD) name server** → This is the actual top level domain server that accepts the request based on domain name.
- **Authoritive name server** → This server actually resolves the IP Address belonging to the entire domain name of the website and returns the IP address as machine-readable format.

```mermaid
flowchart TD
    
    A["Root level name servers"] --> B["TLD (.com, .io, .in)"]
    B --> C["Authority name server (login.ab.com, leetcode.com)"]
    C --> |IP Address| B
    B --> |IP Address| A
```

### Caching in DNS
Caching is used for temporary storage of the DNS records that are frequently getting accessed. Browser first looks into the cache, and if it is not found, then it will look for the authoritive source for resolving the DNS. There is a trade-off between Consistency and Performance, as Caching improves the query performance, but it is eventual consistence.

```mermaid
flowchart TD
    A["Browser"] --> B["Cache"]
    B --> |No Record| A
    A --> C["Authorize Source"] 
    C --> |IP Address| A
    C --> |IP Address| B
```
### DNS ensures:
- Resilience 
- Availability
- Performance over Consistency
