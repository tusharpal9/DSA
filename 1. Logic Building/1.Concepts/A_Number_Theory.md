# A. Number Theory — Notes in Simple English

> **What this chapter is about:** how computers store numbers (binary, hex), how to do "clock arithmetic" (modulo), and a few classic algorithms (GCD, fast power, primes). These appear in coding interviews (math tag problems, hashing, bit manipulation) and in real systems (hashing, encryption, checksums).
>
> **How to study:** read the simple explanation → run the Python example → open 2 sources from "Read more" → solve the practice problems.

[⬅ Back to index](1.md)

---

## 1. Number systems: Decimal, Binary, Octal, Hexadecimal

**What it is (simple):** A number system is a way of writing numbers using a fixed set of digits. The **base** tells how many digits you have.

| System | Base | Digits | Python prefix |
|---|---|---|---|
| Decimal | 10 | 0-9 | none |
| Binary | 2 | 0, 1 | `0b` |
| Octal | 8 | 0-7 | `0o` |
| Hexadecimal | 16 | 0-9, A-F | `0x` |

Every position is worth "base to the power of position". In decimal, `345 = 3×100 + 4×10 + 5×1`. In binary, `1011 = 1×8 + 0×4 + 1×2 + 1×1 = 11`.

**Example:**
```python
print(0b1011, 0o17, 0xFF)   # 11 15 255
```

**Why it matters:** computers only store 0s and 1s, so binary is the real language of memory. Hex is a short way to write binary (1 hex digit = 4 bits), used in colours (`#FF5733`), memory addresses, hashes (SHA-256 output), and UUIDs.

**Remember it:** *"Hex is binary in groups of 4."* `1111 1111` = `F F` = 255.

**Read more:**
- 📄 [Positional notation (Wikipedia)](https://en.wikipedia.org/wiki/Positional_notation)
- 📄 [Binary number (Wikipedia)](https://en.wikipedia.org/wiki/Binary_number) · [Hexadecimal (Wikipedia)](https://en.wikipedia.org/wiki/Hexadecimal)
- 📄 [GeeksforGeeks — types of number systems](https://www.geeksforgeeks.org/maths/how-many-types-of-number-systems-are-there/)
- 🎥 Search YouTube: "CS50 binary" (Harvard CS50 Lecture 0 explains binary very clearly)

---

## 2. Conversion between number systems

**What it is (simple):**
- **Any base → decimal:** multiply each digit by base^position and add.
- **Decimal → any base:** keep dividing by the base and write down the remainders, then read them **bottom to top**.
- **Binary ↔ hex:** group bits in 4s from the right. **Binary ↔ octal:** group in 3s.

**Example (decimal 13 → binary):**
```
13 ÷ 2 = 6 remainder 1
 6 ÷ 2 = 3 remainder 0
 3 ÷ 2 = 1 remainder 1
 1 ÷ 2 = 0 remainder 1     → read bottom-up: 1101
```
```python
print(bin(13), oct(13), hex(13))   # 0b1101 0o15 0xd
print(int("1101", 2), int("ff", 16))  # 13 255

def to_base(n, b):
    digits = "0123456789ABCDEF"
    if n == 0: return "0"
    out = []
    while n:
        n, r = divmod(n, b)
        out.append(digits[r])
    return "".join(reversed(out))
```

**Why it matters:** interview questions like "convert to base 7", "Excel column title", "add binary strings" are this exact idea. It also builds intuition for bit manipulation.

**Remember it:** *"Divide, collect remainders, read upwards."*

**Read more:**
- 📄 [Python built-ins `bin`, `oct`, `hex`, `int`](https://docs.python.org/3/library/functions.html)
- 💻 Practice: [Base 7](https://leetcode.com/problems/base-7/) · [Add Binary](https://leetcode.com/problems/add-binary/) · [Excel Sheet Column Title](https://leetcode.com/problems/excel-sheet-column-title/) · [Convert to Base -2](https://leetcode.com/problems/convert-to-base-2/)

---

## 3. Arithmetic operations (in binary) + how negatives and decimals are stored

**What it is (simple):**
- Binary addition works like decimal: `1 + 1 = 10` (write 0, carry 1).
- **Negative numbers** use **two's complement**: flip all bits and add 1. This lets the CPU use the same adder for plus and minus.
- **Decimals** (floats) use **IEEE 754**: sign + exponent + fraction, like scientific notation in binary. Many decimals (like 0.1) cannot be stored exactly.
- **Bit operators:** `&` AND, `|` OR, `^` XOR, `~` NOT, `<<` left shift (×2), `>>` right shift (÷2).

**Example:**
```python
print(0.1 + 0.2 == 0.3)          # False! floating-point rounding
print(abs(0.1 + 0.2 - 0.3) < 1e-9)  # True — compare floats with a tolerance
print(5 << 1, 5 >> 1, 5 & 3, 5 | 3, 5 ^ 3)   # 10 2 1 7 6
```

**Why it matters:** float precision bugs are real in ML (why we use `float32`/`bfloat16`, why loss can become `NaN`). Bit tricks are a common interview tag (single number with XOR, count set bits). Quantization (INT8/INT4) in LLMs is "store numbers with fewer bits".

**Remember it:** *"Floats are approximations, ints are exact."* and *"XOR of a number with itself is 0."*

**Read more:**
- 📄 [Two's complement (Wikipedia)](https://en.wikipedia.org/wiki/Two%27s_complement)
- 📄 [Floating-point arithmetic (Wikipedia)](https://en.wikipedia.org/wiki/Floating-point_arithmetic) · [Python docs: floating point issues](https://docs.python.org/3/tutorial/floatingpoint.html)
- 💻 Practice: [Single Number](https://leetcode.com/problems/single-number/) · [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) · [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) · [Counting Bits](https://leetcode.com/problems/counting-bits/)

---

## 4. Modular arithmetic

**What it is (simple):** "Clock arithmetic". `a mod n` is the **remainder** after dividing `a` by `n`. On a 12-hour clock, 10 o'clock + 5 hours = 3 o'clock, because `(10 + 5) mod 12 = 3`.

Useful rules (they let you keep numbers small):
- `(a + b) mod n = ((a mod n) + (b mod n)) mod n`
- `(a × b) mod n = ((a mod n) × (b mod n)) mod n`
- Division does **not** work directly — you need a **modular inverse** (see Fermat below).

**Example:**
```python
MOD = 10**9 + 7
print((10 + 5) % 12)            # 3
print(pow(2, 100, MOD))         # fast modular power: 2^100 mod MOD
print(-7 % 3)                   # 2  (Python always returns a non-negative result here)
```

**Why it matters:**
- Coding problems say "return the answer modulo 10^9+7" to stop numbers getting huge.
- **Hashing:** `hash(key) % table_size` decides which bucket a key goes in (hash maps, sharding, consistent hashing).
- Circular arrays: `next_index = (i + 1) % n`.
- Encryption (RSA, Diffie-Hellman) is built on modular arithmetic.

**Remember it:** *"Mod = remainder = clock."* Take mod after every step so numbers never explode.

**Read more:**
- 🎥 [Khan Academy — Cryptography unit (modular arithmetic lessons)](https://www.khanacademy.org/computing/computer-science/cryptography)
- 📄 [Modular arithmetic (Wikipedia)](https://en.wikipedia.org/wiki/Modular_arithmetic)
- 📄 [CP-Algorithms — Binary exponentiation](https://cp-algorithms.com/algebra/binary-exp.html)
- 📘 MIT *Mathematics for Computer Science*, chapter "Number Theory" — [free PDF](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)
- 💻 Practice: [Pow(x, n)](https://leetcode.com/problems/powx-n/) · [Super Pow](https://leetcode.com/problems/super-pow/) · [Rotate Array](https://leetcode.com/problems/rotate-array/)

---

## 5. Greatest Common Divisor (GCD) and LCM

**What it is (simple):** GCD of two numbers is the **biggest number that divides both** exactly. LCM is the **smallest number both divide into**.
- GCD(12, 18) = 6 · LCM(12, 18) = 36
- Shortcut: `LCM(a, b) = a × b / GCD(a, b)`

**Example:**
```python
import math
print(math.gcd(12, 18), math.lcm(12, 18))   # 6 36

def gcd(a, b):            # Euclid's algorithm (see topic 8)
    while b:
        a, b = b, a % b
    return a
```

**Why it matters:** simplifying fractions, problems like "can you measure exactly X litres with two jugs", repeating patterns ("when do two events coincide" = LCM), and it's the base of modular inverse and RSA.

**Remember it:** *"GCD = biggest common piece. LCM = first common meeting point."*

**Read more:**
- 📄 [Greatest common divisor (Wikipedia)](https://en.wikipedia.org/wiki/Greatest_common_divisor)
- 📄 [CP-Algorithms — Euclidean algorithm for GCD](https://cp-algorithms.com/algebra/euclid-algorithm.html)
- 💻 Practice: [Find Greatest Common Divisor of Array](https://leetcode.com/problems/find-greatest-common-divisor-of-array/) · [Greatest Common Divisor of Strings](https://leetcode.com/problems/greatest-common-divisor-of-strings/) · [Water and Jug Problem](https://leetcode.com/problems/water-and-jug-problem/)

---

## 6. Congruence (congruency)

**What it is (simple):** `a ≡ b (mod n)` means **a and b leave the same remainder** when divided by n. Example: `17 ≡ 5 (mod 12)` because both give remainder 5. It's just a cleaner way to say "same position on the clock".

You can add, subtract and multiply both sides of a congruence, like an equation.

**Example:** "Is today + 100 days a Monday?" Today is Thursday (day 4). `(4 + 100) mod 7 = 104 mod 7 = 6` → Saturday. 100 days ≡ 2 days (mod 7).

```python
def congruent(a, b, n):
    return (a - b) % n == 0
print(congruent(17, 5, 12))   # True
```

**Why it matters:** grouping by remainder is a common trick, e.g. "count subarrays whose sum is divisible by k" — two prefix sums with the same remainder mean the subarray between them is divisible by k.

**Remember it:** *"Congruent = same remainder = same seat on the clock."*

**Read more:**
- 📄 [Modular arithmetic — Congruence (Wikipedia)](https://en.wikipedia.org/wiki/Modular_arithmetic#Congruence)
- 💻 Practice: [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) · [Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) · [Pairs of Songs With Total Durations Divisible by 60](https://leetcode.com/problems/pairs-of-songs-with-total-durations-divisible-by-60/)

---

## 7. Fermat's Little Theorem

**What it is (simple):** If `p` is a **prime** and `a` is not a multiple of `p`, then:

`a^(p-1) ≡ 1 (mod p)`

The useful consequence: the **modular inverse** of `a` (the number you multiply by to "divide" by `a`) is `a^(p-2) mod p`.

**Example:** p = 7, a = 3 → `3^6 = 729`, and `729 mod 7 = 1` ✅

```python
MOD = 10**9 + 7                    # a prime
def mod_inverse(a, p=MOD):
    return pow(a, p - 2, p)        # Fermat
# "divide" 10 by 4 under MOD:
print(10 * mod_inverse(4) % MOD)
print(pow(4, -1, MOD) == mod_inverse(4))   # Python 3.8+ can do inverse directly
```

**Why it matters:** computing combinations `nCr mod p` (needs division), primality tests (Fermat / Miller-Rabin), and RSA encryption.

**Remember it:** *"Prime p: a to the (p-1) is 1. So a to the (p-2) is 1/a."*

**Read more:**
- 📄 [Fermat's little theorem (Wikipedia)](https://en.wikipedia.org/wiki/Fermat%27s_little_theorem)
- 📄 [CP-Algorithms — Modular multiplicative inverse](https://cp-algorithms.com/algebra/module-inverse.html)
- 📄 [RSA cryptosystem (Wikipedia)](https://en.wikipedia.org/wiki/RSA_(cryptosystem)) — see how Fermat/Euler make encryption work
- 💻 Practice: [Count All Valid Pickup and Delivery Options](https://leetcode.com/problems/count-all-valid-pickup-and-delivery-options/) · CSES "Exponentiation II" in the [CSES Problem Set](https://cses.fi/problemset/)

---

## 8. Euclid's Division Algorithm (and Extended Euclid)

**What it is (simple):**
- **Division algorithm:** any integer `a` can be written as `a = b × q + r`, with `0 ≤ r < b` (quotient q, remainder r). In Python: `q, r = divmod(a, b)`.
- **Euclid's GCD algorithm:** `gcd(a, b) = gcd(b, a mod b)`, and `gcd(a, 0) = a`. Keep replacing until the remainder is 0. It's very fast: O(log min(a, b)).
- **Extended Euclid:** also finds x, y such that `a·x + b·y = gcd(a, b)`. This gives modular inverses even when the modulus is **not** prime.

**Example:**
```
gcd(48, 18): 48 = 18×2 + 12 → gcd(18, 12)
             18 = 12×1 + 6  → gcd(12, 6)
             12 = 6×2 + 0   → gcd = 6
```
```python
def ext_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = ext_gcd(b, a % b)
    return g, y, x - (a // b) * y

print(ext_gcd(48, 18))   # (6, -1, 3)  →  48*(-1) + 18*3 = 6
```

**Why it matters:** one of the oldest algorithms (about 2,300 years old) and a classic "explain the complexity" question. Extended Euclid is used in RSA key generation.

**Remember it:** *"Big mod small, swap, repeat, until zero."*

**Read more:**
- 📄 [Euclidean algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Euclidean_algorithm) · [Extended Euclidean algorithm](https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm)
- 📄 [CP-Algorithms — Extended Euclidean algorithm](https://cp-algorithms.com/algebra/extended-euclid-algorithm.html)
- 📄 [Division algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Division_algorithm)

---

## ➕ Extra topic worth knowing: Primes and the Sieve of Eratosthenes

**What it is (simple):** A prime has exactly two divisors: 1 and itself. To check one number, test divisors up to `√n`. To find **all** primes up to N, use the **sieve**: start with all numbers marked "prime", then cross out multiples of 2, 3, 5, … The ones left are primes. Time: O(N log log N).

```python
def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0:2] = [False, False]
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    return [i for i, p in enumerate(is_prime) if p]
print(sieve(30))   # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

**Read more:** [Sieve of Eratosthenes (Wikipedia)](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes) · [CP-Algorithms — Sieve](https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html) · 💻 [Count Primes](https://leetcode.com/problems/count-primes/)

---

## 📚 Whole-chapter resources (go deeper)
| Type | Resource | Why |
|---|---|---|
| 📘 Free book | [MIT *Mathematics for Computer Science* (Lehman, Leighton, Meyer)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf) — Number Theory chapter | Rigorous but readable; the standard |
| 🎥 Free course | [MIT OCW 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/) | Lectures for the same book |
| 🎥 Free | [Khan Academy — Cryptography](https://www.khanacademy.org/computing/computer-science/cryptography) | Very beginner-friendly modular arithmetic + primes |
| 📄 Free | [CP-Algorithms — Algebra section](https://cp-algorithms.com/) | Code-focused, interview/competitive angle |
| 💻 Practice | [LeetCode Math tag](https://leetcode.com/tag/math/) · [Project Euler](https://projecteuler.net/) | Project Euler is great for number theory fun |

## ✅ Self-check (answer without looking)
1. Convert 45 to binary and to hex.
2. Why is `0.1 + 0.2 != 0.3` in Python?
3. What is `(7 × 8) mod 5`? Compute it two ways.
4. Find gcd(84, 36) by hand using Euclid.
5. Why do coding problems ask for answers "mod 10^9 + 7"?
