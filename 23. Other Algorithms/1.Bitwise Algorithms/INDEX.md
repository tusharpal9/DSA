# 23.1 Bitwise Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟡 SHOULD (2-3 days)**  
> **Focus on:** XOR tricks, count bits, single number, subsets via bitmask.  
> **Skip / later:** Advanced bit DP.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- Binary representation, two's complement (negative numbers)
- Bitwise operators: AND, OR, XOR, NOT, left shift `<<`, right shift `>>`
- Check/set/clear/toggle a bit at position i: `n & (1<<i)`, `n | (1<<i)`, `n & ~(1<<i)`, `n ^ (1<<i)`
- Count set bits (Brian Kernighan's algorithm: `n & (n-1)` clears lowest set bit)

### Intermediate
- XOR tricks: find the single non-repeating number (XOR of all = unique element), swap without temp variable
- Check power of 2 (`n & (n-1) == 0`), check if bit i is the only set bit
- Bit masking for subsets (represent a set of n elements as an n-bit integer — bridges to Backtracking/DP bitmask)
- Left-most/right-most set bit tricks (`n & (-n)` isolates lowest set bit)

### Advanced
- Bitwise DP (bitmask DP — see Topic 21/22)
- Building a **Trie of binary representations (XOR Trie)** for Maximum XOR of Two Numbers in an Array
- Counting bits DP (`dp[i] = dp[i>>1] + (i&1)`)
- Gray Code generation and properties
- Bit manipulation tricks for subsets: iterate all subsets of a bitmask (`for sub in range(mask, 0, -1) & mask` pattern)

### Extra-Hard / Competitive
- SOS DP (Sum over Subsets) using bitmask techniques (see Topic 22)
- Fast exponentiation using bit manipulation (binary exponentiation, O(log n))
- Bitwise tricks for competitive programming: population count tricks (`popcount` via lookup tables for O(1) per query), de Bruijn sequences for bit position lookup

---

## 🌍 Best Resources
- 📄 [Bit Manipulation cheat sheet (GfG)](https://www.geeksforgeeks.org/bit-tricks-competitive-programming/)
- 🎥 **NeetCode — Bit Manipulation playlist**
- 📘 [CP-Algorithms — Bit manipulation section](https://cp-algorithms.com/algebra/all-submasks.html) (subset iteration, SOS DP)
- 🎥 [Errichto — Bitmask tricks tutorial](https://www.youtube.com/watch?v=KioAOe1eMWc)

## 🧩 Curated Problems
**Easy**
`single-number` · `number-of-1-bits` · `counting-bits` · `missing-number` · `power-of-two` · `hamming-distance`

**Medium**
`single-number-ii` · `single-number-iii` · `sum-of-two-integers` (add without +/-) · `bitwise-and-of-numbers-range` · `reverse-bits` · `divide-two-integers`

**Hard**
`maximum-xor-of-two-numbers-in-an-array` (XOR Trie) · `count-triplets-that-can-form-two-arrays-of-equal-xor`

**Extra-Hard**
- Maximum XOR With an Element From Array (`maximum-xor-with-an-element-from-array` — offline Trie + sorting)
- Implement SOS DP for "sum over all subsets" problem

## ✅ Mastery Checklist
- [ ] All basic bit tricks (isolate lowest bit, clear lowest bit, popcount) memorized cold
- [ ] Implemented an XOR Trie and solved Maximum XOR problem
- [ ] Comfortable representing/iterating subsets via bitmasks for DP/backtracking
