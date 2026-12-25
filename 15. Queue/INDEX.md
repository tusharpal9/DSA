# 15. Queue

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD**  
> **Focus on:** BFS, circular queue, task scheduler. Thread-safe/blocking queue is useful for AI serving rounds.  
> **Skip / later:** Lazy-deletion priority queues.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- FIFO principle; array-based (circular buffer) vs linked-list-based implementation
- Enqueue/Dequeue/Front/isEmpty — all O(1) with circular array or deque
- Circular Queue implementation (handle wrap-around indices correctly)

### Intermediate
- Queue via two Stacks (amortized O(1) per operation)
- BFS traversal using Queue (Tree level order, Graph BFS) — the single biggest use-case, bridges to Tree/Graph topics
- Priority Queue basics (conceptual bridge to Heap, Topic 18)

### Advanced
- Multi-source BFS pattern (rotting oranges, 01 matrix)
- Sliding Window Maximum using **Deque** (Monotonic Queue) — O(n)
- Task Scheduler (queue + cooldown simulation with heap/counter)
- Design Circular Queue / Circular Deque (LeetCode design questions)
- Number of Recent Calls (queue-based rate limiting — real system design connection)

### Extra-Hard / Competitive
- Design a thread-safe / concurrent queue (producer-consumer problem) — bridges to OS/Concurrency (see CS Fundamentals folder)
- Implement a blocking queue with condition variables (systems-level, asked in senior SDE rounds)
- Priority-aware queue with lazy deletion (used in Dijkstra/A* implementations at scale)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Queue/BFS playlist**
- 📘 Striver's Stack & Queue sheet: https://takeuforward.org/data-structure/stack-and-queue-data-structure/
- 🎥 [Abdul Bari — Queue & Circular Queue]
- 📄 [Producer-Consumer problem explained (GfG)](https://www.geeksforgeeks.org/producer-consumer-solution-using-threads-in-java/) (concept applies language-agnostic)

## 🧩 Curated Problems
**Easy**
`implement-queue-using-stacks` · `number-of-recent-calls` · `design-circular-queue`

**Medium**
`rotting-oranges` · `01-matrix` · `task-scheduler` · `design-circular-deque` · `dota2-senate` (queue simulation) · `open-the-lock` (BFS via queue)

**Hard**
`sliding-window-maximum` (monotonic deque) · `shortest-subarray-with-sum-at-least-k`

**Extra-Hard**
- Implement a thread-safe bounded blocking queue (Python `threading` + `Condition`)
- Implement Producer-Consumer with multiple producers/consumers correctly (no busy-waiting)

## ✅ Mastery Checklist
- [ ] Comfortable implementing circular queue with correct wrap-around logic
- [ ] Solved multi-source BFS grid problems fluently
- [ ] Implemented sliding window maximum via monotonic deque in O(n)
- [ ] Understand producer-consumer concurrency pattern (connects to CS Fundamentals/OS)
