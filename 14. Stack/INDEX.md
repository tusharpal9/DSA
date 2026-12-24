# 14. Stack

> **⭐ Priority for my target (senior AI engineer roles): 🟢 MUST**  
> **Focus on:** Monotonic stack, min stack, histogram, decode string, basic calculator II.  
> **Skip / later:** Basic calculator III, interpreter design.

## 📚 Concepts (Basic → Extra-Hard)

### Basic
- LIFO principle, array-based vs linked-list-based implementation
- Push/pop/peek/isEmpty — all O(1)
- Balanced parentheses / bracket matching

### Intermediate
- **Monotonic Stack** pattern (increasing/decreasing) — huge interview pattern:
  - Next Greater Element / Next Smaller Element (both directions)
  - Daily Temperatures, Stock Span Problem
- Min Stack (O(1) getMin — auxiliary stack or encoded single-stack trick)
- Stack-based expression evaluation: infix→postfix (Shunting Yard), postfix evaluation, infix→prefix
- Implement Queue using two Stacks (and vice versa)

### Advanced
- **Largest Rectangle in Histogram** (monotonic stack, O(n)) — classic hard problem, appears everywhere
- **Trapping Rain Water** via stack approach (alternative to two-pointer)
- Basic Calculator I/II/III (stack-based expression parsing with parens, +/-/*//)
- Asteroid Collision, Remove K Digits (greedy + monotonic stack)
- Decode String (nested bracket recursion via stack)

### Extra-Hard / Competitive
- Maximal Rectangle in binary matrix (histogram stack applied row-by-row, O(rows × cols))
- Design a stack that supports `getMin`/`getMax`/`popMax` all in O(1)/O(log n) amortized
- Stack-based iterative Tree/Graph traversal replacing recursion (avoids stack overflow on deep trees) — bridges to Tree/Graph topics
- Function call stack simulation / building your own call-stack-based interpreter (systems depth)

---

## 🌍 Best Resources
- 🎥 **NeetCode — Stack playlist**
- 📘 Striver's Stack & Queue sheet: https://takeuforward.org/data-structure/stack-and-queue-data-structure/
- 🎥 [Abdul Bari — Stack applications: infix/postfix/prefix conversion]
- 📄 [Monotonic Stack pattern deep-dive (LeetCode discuss "Monotonic Stack Summary")](https://leetcode.com/problems/next-greater-element-i/)

## 🧩 Curated Problems
**Easy**
`valid-parentheses` · `min-stack` · `implement-queue-using-stacks` · `baseball-game` · `remove-outermost-parentheses`

**Medium**
`evaluate-reverse-polish-notation` · `daily-temperatures` · `next-greater-element-i` · `next-greater-element-ii` (circular) · `online-stock-span` · `decode-string` · `asteroid-collision` · `car-fleet` · `simplify-path`

**Hard**
`largest-rectangle-in-histogram` · `trapping-rain-water` (stack approach) · `basic-calculator` · `basic-calculator-ii` · `remove-k-digits` · `maximal-rectangle`

**Extra-Hard**
- `basic-calculator-iii` (full expression parser with +,-,*,/,parentheses, nested)
- Design a stack supporting O(1) `getMin`, `getMax`, and `popMax`
- Build an iterative in-order/pre-order/post-order tree traversal using an explicit stack (no recursion)

## ✅ Mastery Checklist
- [ ] Instantly recognize "Next Greater/Smaller Element" pattern → monotonic stack
- [ ] Solved Largest Rectangle in Histogram in O(n) without hints
- [ ] Can convert infix → postfix → evaluate, all via stacks, from memory
