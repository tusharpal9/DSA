# 24. System Design (Low-Level + High-Level Design, HLD/LLD)

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** HLD framework, caching, queues, DB scaling, rate limiter, plus AI-infra designs (LLM gateway, vector search, semantic cache).  
> **Skip / later:** Building Paxos/Raft details beyond a high-level explanation, CRDT internals.
> 📝 **Theory notes (Google Docs):** [System design](https://docs.google.com/document/d/1Zlo9uX2HXJ8hFot2pkRXAhGh614AXWbh7G-yYIY4eJY/edit) · [Cloud](https://docs.google.com/document/d/1rKF8c42E_ePquIsRQ6g9irujNUMzODLri7BrEBV7P3c/edit) · [Data engineering](https://docs.google.com/document/d/1-APJh8n27rUMOF3m0RYzNbwm6KR3Y5RwILl9Qau5ug8/edit) · [Engineering and deployment](https://docs.google.com/document/d/1JRSr7EyGZcTjYOu6XHxs1n5jHRhfAAcuiXs_GoovKKg/edit) — see [`SYNC.md`](../SYNC.md)

> Top product companies (Google, Microsoft, Amazon, Atlassian, Uber, Flipkart, Razorpay, Databricks, plus remote-first and NZ tech companies) test System Design heavily for 8+ years candidates — often MORE than pure DSA at your experience level. This folder is as important as any DSA topic here.

## 📚 Concepts (Basic → Extra-Hard)

### Basic — LLD (Low-Level Design / OOD)
- SOLID principles, OOP fundamentals (inheritance vs composition, polymorphism)
- Design Patterns: Creational (Singleton, Factory, Builder), Structural (Adapter, Decorator, Facade), Behavioral (Observer, Strategy, State, Command)
- UML basics (class diagrams) — enough to sketch on a whiteboard/doc
- Classic LLD problems: Parking Lot, Elevator System, Library Management, Tic-Tac-Toe, Chess, Rate Limiter (in-process), Vending Machine

### Intermediate — HLD Foundations
- Client-Server model, DNS, Load Balancers (L4 vs L7), Reverse Proxy
- Horizontal vs Vertical Scaling
- Databases: SQL vs NoSQL tradeoffs, indexing (B+ Tree — connects to Topic 17!), replication (leader-follower), sharding/partitioning strategies (range, hash, consistent hashing — connects to Topic 6!)
- Caching: Cache-aside, write-through, write-back; Cache eviction (LRU — connects to Topic 13!); Redis/Memcached use-cases
- CAP Theorem, PACELC theorem; Consistency models (strong, eventual, causal)
- Message Queues (Kafka, RabbitMQ, SQS) — pub/sub vs point-to-point

### Advanced
- Designing at scale: rate limiters (token bucket, leaky bucket, sliding window counter), URL shortener, distributed unique ID generator (Snowflake), distributed locks (Redlock)
- Consensus algorithms: Paxos, **Raft** (know Raft well — it's the more commonly explained one; leader election, log replication)
- Distributed transactions: 2-Phase Commit, Saga pattern
- CDN design, video streaming design (Netflix/YouTube style), chat system design (WhatsApp/Slack style), news feed design (Facebook/Twitter style)
- Notification system design, distributed task scheduler design

### Extra-Hard / Staff-Level
- Designing a distributed database from scratch (replication + partitioning + consistency tradeoffs combined)
- Designing search infrastructure (inverted index — Elasticsearch internals, relevance ranking)
- Multi-region active-active architecture, disaster recovery (RPO/RTO)
- Designing a distributed rate limiter/config system used by thousands of services (real Staff Engineer-level problem)
- Vector database / embeddings search infra design (bridges directly into `25. ML System Design/`)

### 🤖 AI-Infra Designs (added for senior AI engineer roles — practise these first)
These are the HLD questions an AI engineer is most likely to get. Use the same framework (requirements → estimates → design → deep dive → trade-offs):
- Design an **LLM gateway / proxy** used by many internal teams (auth, per-team rate limits and quotas, model routing, fallback, cost tracking, logging)
- Design a **semantic cache** for LLM responses (embedding lookup, similarity threshold, invalidation, privacy)
- Design a **vector search service** for 100M+ embeddings (ANN index choice HNSW/IVF, sharding, filtering, re-indexing, freshness)
- Design a **document ingestion pipeline** for RAG (parsing PDFs, chunking, embedding at scale, incremental updates, PII redaction)
- Design a **real-time inference API** with p99 latency targets (autoscaling GPUs, batching, queueing, timeouts, canary rollout)
- Design an **LLM observability / tracing system** (prompts, tokens, latency, cost, feedback, eval scores)
- Healthcare angle (from your Optum work): design with **PHI/PII handling, audit logs, data residency and access control** — a strong talking point in interviews

---

## 🌍 Best Resources
- 🎥 **"System Design Interview" — Gaurav Sen (YouTube, free)** — best beginner→intermediate free resource
- 📘 **"System Design Interview – An Insider's Guide" Vol 1 & 2 — Alex Xu** — THE most recommended book, buy both volumes
- 📘 **Designing Data-Intensive Applications — Martin Kleppmann** — the single best book for understanding *why* (replication, partitioning, consensus, consistency) — a must-read, not optional, given your Data Engineering background
- 🎥 [ByteByteGo (Alex Xu's channel) — YouTube, free, excellent visuals]
- 📄 [High Scalability blog](http://highscalability.com/) — real-world architecture case studies
- Paid: **Educative — "Grokking the System Design Interview" & "Grokking the Advanced System Design Interview"** — structured practice with mock problems
- 📄 [Raft Consensus — visual explainer (thesecretlivesofdata.com/raft)](http://thesecretlivesofdata.com/raft/) — best interactive explanation of Raft
- LLD: *Head First Design Patterns* (book) + [Refactoring.Guru](https://refactoring.guru/design-patterns) for pattern reference

## 🧩 Practice Problems
**LLD**: Design Parking Lot · Design Elevator System · Design a Chess Game · Design Splitwise · Design a Rate Limiter (in-memory) · Design LRU Cache as a class (revisit Topic 13 as OOD exercise)

**HLD — Classics**: Design URL Shortener (TinyURL) · Design Instagram/Twitter feed · Design WhatsApp/Chat system · Design Uber/ride-sharing · Design YouTube/Netflix (video streaming) · Design Distributed Cache · Design Rate Limiter (distributed) · Design a Web Crawler · Design Notification System · Design Google Docs (collaborative editing / OT / CRDTs)

**Extra-Hard**: Design a distributed key-value store (like DynamoDB) · Design a search engine's indexing pipeline · Design a payments system (idempotency, ledger design) · Design a distributed job scheduler (like Airflow at scale — relevant to your data eng background!)

## ✅ Mastery Checklist
- [ ] Comfortable driving a 45-min HLD interview end-to-end (requirements → capacity estimate → high-level design → deep dive → tradeoffs)
- [ ] Read Kleppmann's DDIA cover to cover, can discuss replication/partitioning/consensus fluently
- [ ] Solved 15+ HLD problems and 10+ LLD problems with practice partners or mock interviews (Pramp/interviewing.io)
