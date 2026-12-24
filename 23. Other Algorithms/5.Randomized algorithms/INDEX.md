# 23.6 Randomized Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD**  
> **Focus on:** Reservoir sampling, MinHash, LSH, HyperLogLog idea. These connect directly to vector search and data dedup.  
> **Skip / later:** Proofs of randomised bounds.

> Given your Data Science background, this topic should feel like "home turf" — probability + algorithms. Top AI labs specifically probe this intersection.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Las Vegas vs Monte Carlo algorithms (always-correct-but-variable-time vs bounded-time-with-error-probability)
- Randomized QuickSort / Quickselect — expected O(n log n) / O(n), avoids worst-case O(n²) adversarial input
- Random shuffling — **Fisher-Yates Shuffle** (unbiased O(n) shuffle — implement correctly, a classic "looks easy but has subtle bugs" interview question)

### Intermediate
- **Reservoir Sampling** — select k random items from a stream of unknown/large length, O(n) time O(k) space — **extremely relevant to your Data Science background**, directly applicable to streaming ML pipelines
- Randomized Selection (median-of-medians deterministic O(n) vs randomized quickselect expected O(n) — know both, know the tradeoff)
- Random primality testing (Fermat's test, Miller-Rabin — probabilistic primality, relevant to cryptography-adjacent interviews)
- Skip Lists (probabilistic balanced structure, see Topic 22)

### Advanced
- Monte Carlo simulation for estimation problems (e.g., estimating π, integration) — **direct bridge to your ML/statistics background**
- Karger's Algorithm — randomized Min-Cut algorithm, O(V²) with high probability of correctness after repetition
- Randomized incremental construction (used in computational geometry — randomized convex hull, Delaunay triangulation)
- Locality-Sensitive Hashing (LSH) — approximate nearest neighbor search at scale — **highly relevant to ML/AI Engineer roles** (used in vector search, recommendation systems, embeddings similarity search — a MUST-KNOW for modern AI Engineer interviews given RAG/vector DB relevance)

### Extra-Hard / Competitive
- MinHash (estimating Jaccard similarity at scale, used in near-duplicate detection — directly relevant to your data background)
- HyperLogLog (cardinality estimation with tiny memory footprint — used in analytics systems like Redis, BigQuery)
- Count-Min Sketch (frequency estimation in streams with sublinear memory) — relevant to real-time data pipelines
- Randomized rounding for approximation algorithms (LP relaxation + randomized rounding for NP-Hard problems)

---

## 🌍 Best Resources
- 🎥 **MIT 6.046J — Randomized Algorithms lectures** (Karger's Min-Cut, randomized QuickSort): https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/
- 📘 *Randomized Algorithms* — Motwani & Raghavan (the definitive academic textbook)
- 📄 [Mining of Massive Datasets — free book (Stanford)](http://www.mmds.org/) — Ch.3 covers MinHash/LSH in depth, THE best resource connecting randomized algorithms to your ML/AI world
- 📄 [Reservoir Sampling explained (GfG + Jeff Erickson's notes)](https://www.geeksforgeeks.org/reservoir-sampling/)
- 🎥 [Probabilistic Data Structures explained (Bloom Filter, HyperLogLog, Count-Min Sketch) — high-level overview videos on YouTube]

## 🧩 Curated Problems
**Medium**
`shuffle-an-array` (Fisher-Yates) · `random-pick-index` · `random-pick-with-weight` · `linked-list-random-node` (reservoir sampling) · `implement-rand10-using-rand7`

**Hard**
`random-point-in-non-overlapping-rectangles` · `random-pick-with-blacklist`

**Extra-Hard / Design + Systems**
- Implement Reservoir Sampling for k items from an infinite stream
- Implement MinHash for estimating Jaccard similarity between two large sets
- Implement a basic LSH index for approximate nearest-neighbor search over embeddings (connects directly to your AI Engineer work — vector search!)
- Implement Count-Min Sketch for frequency estimation in a data stream
- Implement Karger's randomized Min-Cut algorithm

## ✅ Mastery Checklist
- [ ] Implemented Fisher-Yates shuffle and can prove it's unbiased
- [ ] Implemented Reservoir Sampling from scratch, understand the probability proof
- [ ] Understand LSH/MinHash well enough to discuss vector similarity search design (directly useful for AI Engineer system design rounds)
- [ ] Know the tradeoffs: Bloom Filter vs Count-Min Sketch vs HyperLogLog (different probabilistic structures for different estimation problems)
