# 10. String Algorithms

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Palindromes, anagrams, parsing, Trie, string DP. Know what KMP/Rabin-Karp do in one line each.  
> **Skip / later:** Suffix array/automaton, Aho-Corasick, Manacher's (optional), Z-algorithm implementation.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- String immutability in Python (why `s += char` in a loop is O(n²); use list + join)
- Basic ops: reverse, palindrome check, case conversion, anagram check (sort-based / frequency-based)
- ASCII vs Unicode basics

### Intermediate
- Two-pointer string problems (palindrome variants)
- Sliding window on strings (see Topic 8 — overlaps heavily)
- String parsing (atoi, Roman numeral conversion, tokenizing)
- Longest Common Prefix (horizontal scan, binary search, trie-based)

### Advanced
- **Pattern Matching Algorithms** (must-know cold for top-tier):
  - Naive O(nm)
  - **KMP (Knuth-Morris-Pratt)** — O(n+m), LPS (failure function) construction
  - **Z-Algorithm** — O(n+m), Z-array construction
  - **Rabin-Karp** — rolling hash based, O(n+m) average
- Manacher's Algorithm — O(n) longest palindromic substring (vs O(n²) expand-around-center)
- Trie (Prefix Tree) — insert/search/startsWith, word break using trie, autocomplete systems
- Suffix Array & Suffix Tree — construction (O(n log n) or O(n)) — used for substring queries, LCP array

### Extra-Hard / Competitive
- Suffix Automaton (advanced CP structure for substring counting problems)
- Aho-Corasick Algorithm — multi-pattern string matching (search many patterns simultaneously) — used in real systems (spam filters, DNA matching, intrusion detection)
- Edit Distance variants (Levenshtein, Damerau-Levenshtein) with DP — bridges to Topic 21
- Regular Expression / Wildcard matching via DP or NFA construction

---

## 🌍 Best Resources
- 📘 [CP-Algorithms — String Processing section](https://cp-algorithms.com/#string-processing) — KMP, Z-function, Suffix arrays, Aho-Corasick — the best rigorous free reference
- 🎥 **NeetCode — Trie & String playlist**
- 🎥 [Abdul Bari — KMP Algorithm](https://www.youtube.com/watch?v=V5-7GzOfADQ), [Z-algorithm](https://www.youtube.com/watch?v=CpZh4eF8QBw)
- 📘 *Algorithms on Strings, Trees and Sequences* — Dan Gusfield (deep, academic, best book on the subject)
- Paid: Educative "Grokking Dynamic Programming" has strong string-DP section (edit distance, LCS family)

## 🧩 Curated Problems
**Easy**
`valid-anagram` · `valid-palindrome` · `reverse-string` · `first-unique-character-in-a-string` · `longest-common-prefix` · `implement-strstr`

**Medium**
`longest-palindromic-substring` · `palindromic-substrings` · `group-anagrams` · `string-to-integer-atoi` · `zigzag-conversion` · `decode-ways` · `word-break` · `implement-trie-prefix-tree` · `design-add-and-search-words-data-structure`

**Hard**
`minimum-window-substring` · `text-justification` · `regular-expression-matching` · `wildcard-matching` · `distinct-subsequences` · `word-ladder`

**Extra-Hard / Competitive**
- Implement KMP `strStr()` from scratch (LPS array construction)
- Implement Z-function and solve pattern search with it
- Implement Rabin-Karp with proper rolling hash (avoid collisions)
- Manacher's Algorithm for O(n) longest palindromic substring
- Aho-Corasick: search multiple patterns in one pass (design a basic spam-word filter)

## ✅ Mastery Checklist
- [ ] Implemented KMP, Z-algorithm, Rabin-Karp from scratch (no reference)
- [ ] Built a Trie and solved word search II / autocomplete with it
- [ ] Solved Manacher's algorithm and understand why it's O(n) vs O(n²) expand-around-center
- [ ] Comfortable with all string-DP problems (edit distance, LCS, regex matching)
