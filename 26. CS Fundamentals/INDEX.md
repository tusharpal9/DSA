# 26. CS Fundamentals (OS, DBMS, Computer Networks, OOP)

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD**  
> **Focus on:** GIL / asyncio / multiprocessing, SQL + window functions, ACID/isolation, HTTP/REST/gRPC, processes vs threads.  
> **Skip / later:** CPU scheduling algorithm numericals, Banker's algorithm, C pointer refresh, metaclasses.
> 📝 **Theory notes (Google Docs):** [Foundations → SQL](https://docs.google.com/document/d/1AzNDPxFcUQCGpJxQddL_T_i61fLv2D0JI-V9SCjIo1o/edit) · [Python](https://docs.google.com/document/d/1Rbnn9bs2aMcppKpcdIPCE-Q1UHpa6jV6Mprtj2ituHY/edit) — see [`SYNC.md`](../SYNC.md)

> Top-tier companies (especially product-based like Google, Amazon, Microsoft) test core CS fundamentals for senior candidates to verify depth beyond memorized patterns. Given your C background (however old) and Python-heavy recent years, this folder rebuilds systems-level thinking.

## 📚 26.1 Operating Systems
- Process vs Thread, Process states, Context switching
- CPU Scheduling algorithms: FCFS, SJF, Round Robin, Priority, Multilevel Queue
- Concurrency: Race conditions, Critical Section, Mutex vs Semaphore, Deadlock (conditions + prevention/avoidance — Banker's Algorithm), Producer-Consumer, Dining Philosophers
- Memory Management: Paging, Segmentation, Virtual Memory, Page Replacement (LRU, FIFO, Optimal — connects to Topic 13!)
- File Systems basics, I/O handling
- Python-specific: GIL (Global Interpreter Lock) — **you WILL be asked this as a Python-heavy candidate** — know why it exists, its impact on multi-threading vs multi-processing, `asyncio` vs `threading` vs `multiprocessing`

**Resources**: 📘 *Operating System Concepts* — Silberschatz ("Dinosaur book", the standard) · 🎥 [Gate Smashers OS playlist (YouTube, free, exam-focused but rigorous)] · 📄 [Python GIL explained (Real Python)](https://realpython.com/python-gil/)

## 📚 26.2 Database Management Systems (DBMS)
- ACID properties, Transactions, Isolation levels (Read Uncommitted → Serializable), concurrency control (2PL, MVCC)
- Normalization (1NF-BCNF), indexing (B+ Tree — connects to Topic 17!), query optimization basics
- SQL mastery: joins, window functions, CTEs, query execution plans (`EXPLAIN`) — **you likely already know a lot of this from DS work, formalize it**
- NoSQL types: Document (MongoDB), Key-Value (Redis/DynamoDB), Column-family (Cassandra), Graph (Neo4j) — when to use which
- Replication & Sharding (connects directly to System Design folder)

**Resources**: 📘 *Database System Concepts* — Silberschatz, Korth · **Designing Data-Intensive Applications** (Kleppmann, again — the best cross-cutting resource) · 🎥 [CMU 15-445 Database Systems (free, full course, phenomenal depth)](https://15445.courses.cs.cmu.edu/)

## 📚 26.3 Computer Networks
- OSI Model & TCP/IP model, TCP vs UDP, 3-way handshake
- HTTP/HTTPS, REST APIs, DNS resolution, Load Balancing (connects to System Design)
- WebSockets vs HTTP polling, gRPC basics (protobuf) — relevant for ML model serving APIs
- Basic security: TLS/SSL handshake, symmetric vs asymmetric encryption

**Resources**: 🎥 [Gate Smashers CN playlist] · 📘 *Computer Networking: A Top-Down Approach* — Kurose & Ross (the standard textbook) · 📄 [High Performance Browser Networking (free book, Ilya Grigorik)](https://hpbn.co/)

## 📚 26.4 OOP & Language Depth
- OOP pillars (Encapsulation, Abstraction, Inheritance, Polymorphism) with real Python examples
- Python internals: how `list`/`dict`/`set` work under the hood, mutable vs immutable, decorators, generators/iterators, context managers, `*args`/`**kwargs`, metaclasses (advanced)
- Memory management in Python (reference counting + garbage collection, `__slots__` for memory optimization)
- Old C recall (light refresh, since you mention 1-2 yrs C): pointers, manual memory management (`malloc`/`free`), structs — mainly so you're not caught off guard if asked to reason about memory/pointers conceptually

**Resources**: 📘 *Fluent Python* — Luciano Ramalho (best deep-dive into Python internals) · 📄 [Python docs — Data Model](https://docs.python.org/3/reference/datamodel.html) · 🎥 [CS50 (Harvard) — for C refresh, free]

## 🧩 Practice
- Implement a basic thread-safe LRU cache with locks (OS + DS combined)
- Write SQL queries with window functions, self-joins, and analyze `EXPLAIN` plans on a real dataset
- Explain Python GIL's effect on a CPU-bound vs I/O-bound multi-threaded program, then fix with multiprocessing/asyncio
- Simulate Producer-Consumer with Python `threading`/`queue.Queue`

## ✅ Mastery Checklist
- [ ] Can explain GIL, asyncio vs threading vs multiprocessing correctly and confidently
- [ ] Comfortable with SQL joins/window functions/indexing/isolation levels
- [ ] Understand TCP handshake, HTTP basics, and how load balancers/DNS fit into a request's lifecycle
- [ ] Can explain deadlock conditions and at least one prevention strategy
