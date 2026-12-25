# 13. Linked List

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Reverse, merge, fast/slow, LRU cache, merge-k-lists.  
> **Skip / later:** XOR linked list, persistent/lock-free lists, skip list implementation (concept only).

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Singly Linked List: node structure, insert/delete at head/tail/middle
- Traversal, search, reverse (iterative + recursive)
- Doubly Linked List — insert/delete both directions
- Circular Linked List

### Intermediate
- Fast & Slow pointers: find middle, detect cycle (Floyd's), find cycle start
- Merge two sorted linked lists, merge K sorted lists (heap-based)
- Reverse in groups of K, reverse between positions m-n
- Remove Nth node from end (two-pointer with gap)
- Palindrome check on linked list (find middle + reverse half + compare)
- Intersection point of two linked lists (two-pointer length-diff trick, or the elegant "switch heads" trick)

### Advanced
- **LRU Cache** implementation (Doubly Linked List + HashMap) — canonical design question
- Copy List with Random Pointer (O(n) with hashmap, O(1) extra space with interleaving trick)
- Flatten a multilevel doubly linked list
- Add Two Numbers represented as linked lists (with carry propagation)
- Sort a Linked List in O(n log n) O(1) space (merge sort adaptation)
- Skip List — probabilistic alternative to balanced BST (O(log n) expected), used in Redis internals — great to mention in interviews to show depth

### Extra-Hard / Competitive
- LFU Cache (harder than LRU — multiple frequency-bucket doubly linked lists + hashmap)
- XOR Linked List (memory-efficient doubly linked list using pointer XOR trick)
- Persistent Linked List (functional/immutable versions — used in functional programming / version control systems)
- Concurrent/lock-free linked list operations (systems-level depth, mention in senior-level system design)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Linked List playlist**: https://neetcode.io/practice
- 📘 Striver's Linked List sheet: https://takeuforward.org/linked-list/linked-list-topics-to-be-covered/
- 🎥 [Abdul Bari — Linked List basics & Floyd's Cycle proof]
- 📘 CLRS Ch.10 (Elementary Data Structures — LL section)
- Paid: AlgoExpert Linked List module (very clean visualizations for reversal/merge patterns)

## 🧩 Curated Problems
**Easy**
`reverse-linked-list` · `merge-two-sorted-lists` · `linked-list-cycle` · `palindrome-linked-list` · `remove-duplicates-from-sorted-list` · `middle-of-the-linked-list`

**Medium**
`add-two-numbers` · `remove-nth-node-from-end-of-list` · `reorder-list` · `linked-list-cycle-ii` · `rotate-list` · `odd-even-linked-list` · `copy-list-with-random-pointer` · `swap-nodes-in-pairs` · `partition-list` · `sort-list`

**Hard**
`merge-k-sorted-lists` · `reverse-nodes-in-k-group` · `lru-cache` · `flatten-a-multilevel-doubly-linked-list`

**Extra-Hard**
- `lfu-cache` (full O(1) get/put implementation)
- Design a Skip List from scratch (`design-skiplist`)
- XOR Linked List implementation (C-style pointer manipulation exercise, good bridge back to your C background)

## ✅ Mastery Checklist
- [ ] Reverse a linked list iteratively AND recursively without hesitation
- [ ] Implement LRU Cache in <15 minutes, O(1) get/put
- [ ] Solved merge-k-sorted-lists both via heap and via divide-and-conquer merge
- [ ] Understand Skip List enough to explain its use in Redis
