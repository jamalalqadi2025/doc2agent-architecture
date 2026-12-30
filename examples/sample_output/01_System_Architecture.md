# System Architecture & Auth

> الصفحات: `1` – `14`

## High-Level Topology
- API Gateway handles TLS termination, rate limiting, and JWT verification.
- Core domain services communicate asynchronously via event bus for order & inventory updates.

### مخطط مستخرج (صفحة 6)

```mermaid
flowchart LR
    Client["Web / Mobile Client"] --> GW["API Gateway"]
    GW --> Auth["Auth Service (RBAC)"]
    GW --> Orders["Orders Service"]
    Orders --> Bus["Event Bus"]
    Bus --> Inv["Inventory Service"]
```
