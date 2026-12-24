# H. Applications of Mathematics in Computer Science (and AI) — Notes in Simple English

> **What this chapter is about:** connecting chapters A-G to real systems, so you can say in an interview **where** each idea is used. This "where is it used" link is also what makes the maths stick in memory.

[⬅ Back to index](1.md)

---

## Quick map: maths → where it's used
| Area | Maths it uses | Chapter |
|---|---|---|
| Algorithms & data structures | counting, recurrences, logic, induction, graphs | B, C, F |
| Machine learning & LLMs | linear algebra, calculus, probability, statistics | D, E, G |
| Cryptography & security | number theory, modular arithmetic, primes | A |
| Databases & information retrieval | sets, relations, logic, probability | C, G |
| Networks & distributed systems | graphs, modular hashing, probability | A, F, G |
| Computer graphics & vision | linear algebra (transformations), calculus | D, E |
| Compilers & automata | logic, sets, graphs (state machines) | C, F |

---

## 1. Algorithms and data structures

**Simple explanation:** maths tells you **if an algorithm is correct and how fast it is**.
- **Complexity:** counting + recurrences (B) → Big-O, Master theorem.
- **Correctness:** induction and loop invariants (C) prove a loop/recursion always gives the right answer.
- **Graphs (F):** shortest paths, dependency ordering, connected components.
- **Hashing:** modular arithmetic (A) + pigeonhole (B) explain why hash maps are O(1) on average and why collisions happen.

**Example:** binary search halves the search space each step → `T(n) = T(n/2) + 1` → O(log n). For 1 billion items, that's only ~30 steps.

**Read more:** CLRS *Introduction to Algorithms* (book) · [MIT 6.006 (free)](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · folder [`2. Learn about Complexities`](../../2.%20Learn%20about%20Complexities/INDEX.md)

---

## 2. Machine learning and AI (your main area)

**Simple explanation:** a model is a **function with millions of numbers (weights)**. Linear algebra stores and multiplies them, calculus tells how to adjust them, probability describes the outputs, statistics tells you whether the model is actually good.

| ML idea | Maths behind it |
|---|---|
| Embeddings, semantic search | vectors, dot product, cosine similarity (D) |
| Neural network layer | matrix multiply `y = xW + b` (D) |
| Self-attention | `softmax(QKᵀ / √d) V` — matrix multiply + probability (D, G) |
| Training | gradients, chain rule = backpropagation, gradient descent (E) |
| Classification output | softmax → categorical distribution, cross-entropy loss (G) |
| LLM text generation | sampling from a probability distribution, temperature, top-k/top-p (G) |
| LoRA fine-tuning | low-rank matrix factorisation (D) |
| Quantisation (INT8/INT4) | number representation and rounding (A) |
| PCA / visualising embeddings | eigenvectors, SVD (D) |
| Evaluation, A/B tests | sampling, hypothesis testing, confidence intervals (G) |
| Vector DB / ANN search | geometry of vectors, graphs (HNSW is a graph!), hashing (LSH) (D, F, A) |
| Diffusion models | probability + differential equations (E, G) |

**Example (attention in 5 lines):**
```python
import numpy as np
def attention(Q, K, V):
    scores = Q @ K.T / np.sqrt(K.shape[-1])              # similarity (linear algebra)
    w = np.exp(scores - scores.max(-1, keepdims=True))   # softmax (probability)
    w /= w.sum(-1, keepdims=True)
    return w @ V                                         # weighted average
```

**Read more:**
- 📘 [*Mathematics for Machine Learning* (free)](https://mml-book.github.io/)
- 🎥 [3Blue1Brown — Neural Networks series (includes transformers and attention)](https://www.3blue1brown.com/topics/neural-networks)
- 📄 [The Annotated Transformer](https://nlp.seas.harvard.edu/annotated-transformer/)
- 🎥 Andrej Karpathy — "Neural Networks: Zero to Hero" (YouTube)
- 📄 [Backpropagation (Wikipedia)](https://en.wikipedia.org/wiki/Backpropagation)

---

## 3. Cryptography and security

**Simple explanation:** security relies on maths problems that are **easy one way and very hard to reverse**.
- **RSA:** multiplying two big primes is easy; factoring the result back is extremely hard. Uses modular exponentiation and Fermat/Euler (A).
- **Hash functions (SHA-256):** turn any data into a fixed-size fingerprint; tiny input change → completely different output. Used for passwords, file integrity, blockchains, caching keys.
- **HTTPS/TLS:** key exchange (Diffie-Hellman, modular arithmetic or elliptic curves) + symmetric encryption.

**Example:**
```python
import hashlib
print(hashlib.sha256(b"hello").hexdigest()[:16])
print(hashlib.sha256(b"hellp").hexdigest()[:16])   # completely different
```

**Why it matters for you:** in healthcare AI systems (PHI/PII), you'll talk about encryption at rest/in transit, hashing identifiers, and access control in system design rounds.

**Read more:** [RSA (Wikipedia)](https://en.wikipedia.org/wiki/RSA_(cryptosystem)) · [Cryptographic hash function (Wikipedia)](https://en.wikipedia.org/wiki/Cryptographic_hash_function) · [Khan Academy — Cryptography](https://www.khanacademy.org/computing/computer-science/cryptography) · [Diffie–Hellman key exchange (Wikipedia)](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange)

---

## 4. Databases and information retrieval

**Simple explanation:**
- **Relational databases** are built on sets and relations (C): a table is a relation, `JOIN`/`UNION`/`WHERE` are set and logic operations (**relational algebra**).
- **Indexes** use trees (B+ trees) so lookups are O(log n) instead of scanning everything.
- **Search engines:** inverted index (word → list of documents), ranking with **TF-IDF / BM25** (probability-based scoring), **PageRank** (eigenvector of the link graph — D, F).
- **Modern retrieval / RAG:** dense vectors + cosine similarity, often combined with BM25 (hybrid search).

**Example:** `SELECT * FROM A JOIN B ON A.id = B.id` = pairs from A × B (product rule!) filtered by a logical condition.

**Read more:** [Relational algebra (Wikipedia)](https://en.wikipedia.org/wiki/Relational_algebra) · [Okapi BM25 (Wikipedia)](https://en.wikipedia.org/wiki/Okapi_BM25) · [tf–idf (Wikipedia)](https://en.wikipedia.org/wiki/Tf%E2%80%93idf) · [CMU 15-445 Database Systems (free course)](https://15445.courses.cs.cmu.edu/) · *Introduction to Information Retrieval* — Manning, Raghavan, Schütze (free online, Stanford)

---

## 5. Networks and distributed systems

**Simple explanation:**
- The internet is a **graph**; routing finds shortest paths (Dijkstra / Bellman-Ford ideas) (F).
- **Consistent hashing** (modular arithmetic on a ring, A) spreads data across servers so adding a server moves only a small part of the data.
- **Bloom filters** use probability (G) to answer "definitely not present / maybe present" with tiny memory.
- **Queueing theory** (Poisson arrivals, G) helps size servers and estimate latency.

**Read more:** [Consistent hashing (Wikipedia)](https://en.wikipedia.org/wiki/Consistent_hashing) · [Bloom filter (Wikipedia)](https://en.wikipedia.org/wiki/Bloom_filter) · *Designing Data-Intensive Applications* — Martin Kleppmann · folder [`24. System Design`](../../24.%20System%20Design/INDEX.md)

---

## 6. Computer graphics and computer vision

**Simple explanation:** every rotation, zoom and camera projection is a **matrix multiplication** (D). Images are matrices of pixel values; **convolution** (CNNs) slides a small matrix over the image. Smooth animations and lighting use calculus (E).

**Example:** rotate a point (x, y) by angle θ: multiply by `[[cos θ, −sin θ], [sin θ, cos θ]]`.

**Read more:** [3Blue1Brown — Linear transformations](https://www.3blue1brown.com/topics/linear-algebra) · [Transformation matrix (Wikipedia)](https://en.wikipedia.org/wiki/Transformation_matrix) · [Stanford CS231n — CNNs for Visual Recognition (free notes)](https://cs231n.github.io/)

---

## 7. Compiler design and automata

**Simple explanation:** a compiler reads your code using **formal languages**: regular expressions → **finite state machines** (graphs of states, F) for splitting code into tokens; **grammars** (logic, sets, C) for parsing into a tree.

**Example:** a regex like `\d+` is turned into a tiny state machine: "start → see digit → stay while digits → accept".

**Why it matters for you:** tokenizers, regex-based PII redaction, parsing structured LLM output, and **constrained decoding** (forcing an LLM to output valid JSON) all use state-machine ideas.

**Read more:** [Finite-state machine (Wikipedia)](https://en.wikipedia.org/wiki/Finite-state_machine) · [Regular expression (Wikipedia)](https://en.wikipedia.org/wiki/Regular_expression) · *Compilers: Principles, Techniques and Tools* ("Dragon Book") · [Python `re` docs](https://docs.python.org/3/library/re.html)

---

## 🧠 How to remember all of this (memory technique)
1. **One-line "where used" sentence per topic** — e.g. "Eigenvectors → PCA and PageRank". Say it aloud.
2. **Feynman technique:** explain the topic to a friend (or an imaginary 12-year-old) in simple words. Where you get stuck = what you don't understand yet.
3. **Code it:** a 5-line Python example beats 5 pages of reading.
4. **Multiple sources:** read the simple explanation here → watch one video → read one deeper source (book/Wikipedia). Each source shows a different angle.
5. **Spaced revision:** re-read the "Remember it" lines on day 3, 7 and 21.

## ✅ Self-check
1. Name three places linear algebra appears inside an LLM.
2. Why is RSA hard to break? Which chapter's maths does it use?
3. Which maths idea makes consistent hashing work?
4. How is PageRank related to eigenvectors?
5. Where would a finite state machine help in an LLM application?
