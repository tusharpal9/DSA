# D. Linear Algebra — Notes in Simple English

> **What this chapter is about:** vectors and matrices — the maths that **every ML model and LLM runs on**. Embeddings are vectors, a neural network layer is a matrix multiply, attention is matrix multiplies plus softmax, PCA uses eigenvectors. For an AI engineer this is the most important maths chapter here.

[⬅ Back to index](1.md)

---

## 1. Vectors and vector spaces

**What it is (simple):** a **vector** is a list of numbers that represents a point or an arrow with direction and length. `v = [3, 4]` is an arrow 3 right, 4 up.

Key operations:
- **Add / scale:** `[1,2] + [3,4] = [4,6]`, `2·[1,2] = [2,4]`
- **Length (norm):** `‖[3,4]‖ = √(3² + 4²) = 5`
- **Dot product:** `a·b = a₁b₁ + a₂b₂ + …` → tells how much two vectors point the same way
- **Cosine similarity:** `cos θ = a·b / (‖a‖‖b‖)` → 1 = same direction, 0 = unrelated, −1 = opposite

A **vector space** is a set of vectors where adding and scaling always keeps you inside the set. **Basis** = smallest set of vectors that can build every other vector; **dimension** = how many basis vectors.

**Example:**
```python
import numpy as np
a, b = np.array([1, 2, 3]), np.array([2, 4, 6.5])
cos = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
print(round(cos, 4))   # ~0.9997 → almost the same direction
```

**Why it matters:** **embeddings** (text, images) are vectors with 384-4096 dimensions. Semantic search / RAG = "find vectors with the highest cosine similarity". A word2vec classic: `king − man + woman ≈ queen`.

**Remember it:** *"Vector = arrow. Dot product = how aligned. Cosine = alignment ignoring length."*

**Read more:**
- 🎥 [3Blue1Brown — Essence of Linear Algebra (best visual intuition anywhere)](https://www.3blue1brown.com/topics/linear-algebra)
- 🎥 [Khan Academy — Linear algebra](https://www.khanacademy.org/math/linear-algebra)
- 📄 [Vector space (Wikipedia)](https://en.wikipedia.org/wiki/Vector_space) · [Cosine similarity (Wikipedia)](https://en.wikipedia.org/wiki/Cosine_similarity)
- 📘 [*Mathematics for Machine Learning* (free book), chapters 2-3](https://mml-book.github.io/)

---

## 2. Matrices

**What it is (simple):** a **matrix** is a grid of numbers (rows × columns). Think of it as a **machine that transforms vectors**: multiply a vector by a matrix and you get a rotated/stretched/projected vector.

Key operations:
- **Matrix × vector / matrix × matrix:** row-by-column dot products. `(m×n) @ (n×p) → (m×p)`. Inner sizes must match.
- **Transpose** `Aᵀ`: swap rows and columns.
- **Identity** `I`: 1s on the diagonal, does nothing (like multiplying by 1).
- **Inverse** `A⁻¹`: undoes A (`A A⁻¹ = I`). Only exists if the **determinant ≠ 0**.
- **Rank:** number of truly independent rows/columns (how much information the matrix really has).
- Matrix multiplication is **not commutative**: `AB ≠ BA` in general.

**Example:**
```python
import numpy as np
X = np.random.rand(32, 768)     # batch of 32 embeddings, size 768
W = np.random.rand(768, 10)     # a linear layer: 768 → 10 classes
logits = X @ W                  # shape (32, 10)
print(logits.shape)
```

**Why it matters:** a neural-network **linear layer is `y = xW + b`**. In attention, `Q = XW_q`, `K = XW_k`, `V = XW_v`, and scores = `QKᵀ / √d`. **LoRA** fine-tuning works because a weight update can be approximated by a **low-rank** matrix `A·B`. Shape bugs (`(32,768) @ (10,768)` ❌) are the #1 error in ML code.

**Remember it:** *"Matrix = transformation machine. (m×n)(n×p) → inner sizes must match, outer sizes are the result."*

**Read more:**
- 🎥 [3Blue1Brown — "Linear transformations and matrices", "Matrix multiplication as composition"](https://www.3blue1brown.com/topics/linear-algebra)
- 📄 [Matrix multiplication (Wikipedia)](https://en.wikipedia.org/wiki/Matrix_multiplication)
- 📄 [NumPy linear algebra docs](https://numpy.org/doc/stable/reference/routines.linalg.html)
- 🎥 [MIT 18.06 Linear Algebra — Gilbert Strang (free, legendary)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
- 💻 Practice: [Matrix Diagonal Sum](https://leetcode.com/problems/matrix-diagonal-sum/) · [Transpose Matrix](https://leetcode.com/problems/transpose-matrix/) · [Sparse Matrix Multiplication](https://leetcode.com/problems/sparse-matrix-multiplication/) · [Rotate Image](https://leetcode.com/problems/rotate-image/)

---

## 3. Matrix diagonalization

**What it is (simple):** rewriting a matrix as `A = P D P⁻¹`, where `D` is **diagonal** (numbers only on the diagonal). The columns of `P` are eigenvectors and the diagonal of `D` holds eigenvalues. It means: "change to a better coordinate system, where the matrix only **stretches** along each axis, then change back."

**Example:** computing `A¹⁰⁰` directly is heavy. With diagonalization: `A¹⁰⁰ = P D¹⁰⁰ P⁻¹`, and `D¹⁰⁰` is just each diagonal number to the power 100. (Same trick gives a closed formula for Fibonacci.)

```python
import numpy as np
A = np.array([[2., 1.], [1., 2.]])
vals, P = np.linalg.eig(A)
D = np.diag(vals)
print(np.allclose(A, P @ D @ np.linalg.inv(P)))   # True
```

**Why it matters:** foundation for PCA and SVD; Markov chains / PageRank (repeated multiplication of a matrix) converge to the top eigenvector.

**Remember it:** *"Diagonalize = find the axes where the matrix only stretches."*

**Read more:**
- 📄 [Diagonalizable matrix (Wikipedia)](https://en.wikipedia.org/wiki/Diagonalizable_matrix)
- 🎥 [3Blue1Brown — "Change of basis" and "Eigenvectors and eigenvalues"](https://www.3blue1brown.com/topics/linear-algebra)
- 🎥 MIT 18.06 Strang, Lecture 22 "Diagonalization and powers of A" ([course page](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/))

---

## 4. Eigenvalues and eigenvectors

**What it is (simple):** for a matrix A, an **eigenvector** v is a special direction that **doesn't turn** when A is applied — it only gets **stretched** by a number λ (the **eigenvalue**):

`A v = λ v`

**Example:** imagine stretching a rubber sheet horizontally by 2×. Arrows pointing exactly horizontal stay horizontal (eigenvector, λ = 2). Vertical arrows stay vertical (λ = 1). Diagonal arrows tilt — they're not eigenvectors.

```python
A = np.array([[2., 0.], [0., 1.]])
vals, vecs = np.linalg.eig(A)
print(vals)    # [2. 1.]
```

**Why it matters:**
- **PCA:** eigenvectors of the covariance matrix = directions of maximum variance in data.
- **PageRank:** page importance = the top eigenvector of the link matrix.
- Training stability: very large eigenvalues of the weight/Hessian matrices relate to exploding gradients.

**Remember it:** *"Eigenvector = the direction that stays put; eigenvalue = how much it stretches."*

**Read more:**
- 🎥 [3Blue1Brown — Eigenvectors and eigenvalues](https://www.3blue1brown.com/topics/linear-algebra)
- 📄 [Eigenvalues and eigenvectors (Wikipedia)](https://en.wikipedia.org/wiki/Eigenvalues_and_eigenvectors)
- 📄 [PageRank (Wikipedia)](https://en.wikipedia.org/wiki/PageRank)
- 📘 [*Mathematics for Machine Learning*, chapter 4 "Matrix Decompositions"](https://mml-book.github.io/)

---

## 5. Systems of linear equations

**What it is (simple):** several equations that must all be true at once, e.g.
```
2x + y = 5
 x − y = 1      → x = 2, y = 1
```
In matrix form: **`A x = b`**. Three possibilities: **one solution**, **no solution** (parallel lines), or **infinitely many** (same line).

**Example:**
```python
A = np.array([[2., 1.], [1., -1.]])
b = np.array([5., 1.])
print(np.linalg.solve(A, b))   # [2. 1.]
```

**Why it matters:** **linear regression** has a closed-form solution from a linear system (the "normal equation" `(XᵀX) w = Xᵀy`). Many optimisation and graphics problems reduce to `Ax = b`.

**Remember it:** *"Each equation is a line (or plane). The solution is where they all meet."*

**Read more:**
- 📄 [System of linear equations (Wikipedia)](https://en.wikipedia.org/wiki/System_of_linear_equations)
- 🎥 [3Blue1Brown — "Inverse matrices, column space and null space"](https://www.3blue1brown.com/topics/linear-algebra)
- 🎥 [Khan Academy — Linear algebra: vectors and spaces](https://www.khanacademy.org/math/linear-algebra)

---

## 6. Gaussian elimination

**What it is (simple):** the step-by-step method to solve `Ax = b` by hand: use row operations (swap rows, scale a row, add a multiple of one row to another) to turn the matrix into a **staircase (upper-triangular)** form, then **back-substitute** from the bottom up. Cost: about **O(n³)**.

**Example:**
```
2x + y = 5      R2 ← R2 − ½R1     2x + y   = 5
 x − y = 1      ─────────────→        −1.5y = −1.5  → y = 1 → x = 2
```

**Why it matters:** it's what `np.linalg.solve` does internally (via LU decomposition). It also computes rank, inverse and determinant, and explains why solving big dense systems is expensive (O(n³)) — one reason ML uses iterative methods like gradient descent instead.

**Remember it:** *"Make a staircase, then walk back up."*

**Read more:**
- 📄 [Gaussian elimination (Wikipedia)](https://en.wikipedia.org/wiki/Gaussian_elimination)
- 🎥 MIT 18.06 Strang, Lecture 2 "Elimination with matrices" ([course page](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/))
- 📄 [Paul's Online Math Notes (clear worked examples)](https://tutorial.math.lamar.edu/)

---

## 7. Principal Component Analysis (PCA)

**What it is (simple):** a way to **reduce many features to a few** while keeping as much information (variance) as possible. It finds new axes (principal components) pointing in the directions where data spreads the most, then keeps only the top k.

Steps: 1) centre the data (subtract the mean) → 2) compute the covariance matrix → 3) find its eigenvectors/eigenvalues (or use **SVD**) → 4) keep the top-k eigenvectors → 5) project the data onto them.

**Example:** a dataset of people with height in cm and height in inches — two features, but really one piece of information. PCA finds that one direction and drops the redundant one.

```python
from sklearn.decomposition import PCA
import numpy as np
X = np.random.rand(1000, 768)          # e.g. 1000 embeddings
X2 = PCA(n_components=2).fit_transform(X)
print(X2.shape)                        # (1000, 2) → can plot it
```

**Why it matters:** visualising embeddings in 2D, compressing features, removing noise, speeding up models. **SVD** (the general version) is behind PCA, recommender systems (matrix factorisation) and LoRA's low-rank idea.

**Remember it:** *"PCA = rotate to the directions of biggest spread, keep the top few."*

**Read more:**
- 📄 [Principal component analysis (Wikipedia)](https://en.wikipedia.org/wiki/Principal_component_analysis) · [Singular value decomposition (Wikipedia)](https://en.wikipedia.org/wiki/Singular_value_decomposition)
- 🎥 [StatQuest — "PCA, step by step" (YouTube channel)](https://www.youtube.com/@statquest)
- 📄 [scikit-learn — PCA user guide](https://scikit-learn.org/stable/modules/decomposition.html#pca)
- 📘 [*Mathematics for Machine Learning*, chapter 10 "Dimensionality Reduction with PCA"](https://mml-book.github.io/)

---

## 📚 Whole-chapter resources
| Type | Resource | Why |
|---|---|---|
| 🎥 Free | [3Blue1Brown — Essence of Linear Algebra](https://www.3blue1brown.com/topics/linear-algebra) | Watch first. Builds intuition in ~3 hours |
| 🎥 Free | [MIT 18.06 — Gilbert Strang](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/) | The classic full course |
| 📘 Free | [*Mathematics for Machine Learning* (Deisenroth, Faisal, Ong)](https://mml-book.github.io/) | Linear algebra written for ML people |
| 📘 Free | [Immersive Linear Algebra (interactive book)](http://immersivemath.com/ila/index.html) | Interactive diagrams |
| 🎥 Free | [Khan Academy — Linear algebra](https://www.khanacademy.org/math/linear-algebra) | Slow, step-by-step |
| 💻 Practice | Implement cosine-similarity top-k search and PCA in NumPy (see folder [`28. AI-ML Coding Round`](../../28.%20AI-ML%20Coding%20Round/INDEX.md)) | Turns theory into interview skill |

## ✅ Self-check
1. Shapes: `(64, 512) @ (512, 128)` gives what shape? What about `(64, 512) @ (128, 512)`?
2. What does a cosine similarity of 0 mean for two embeddings?
3. Explain eigenvector in one sentence without formulas.
4. Why do we centre data before PCA?
5. Where is matrix multiplication used inside self-attention?
