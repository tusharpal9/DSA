# E. Calculus — Notes in Simple English

> **What this chapter is about:** how things **change**. Derivatives measure the rate of change; integrals add up tiny pieces. In AI, calculus is how models **learn**: gradient descent uses derivatives to adjust weights, and backpropagation is the chain rule applied many times.

[⬅ Back to index](1.md)

---

## 1. Limits, continuity and differentiation

**What it is (simple):**
- **Limit:** the value a function gets **closer and closer to** as the input approaches a point. `lim (x→0) sin(x)/x = 1`, even though at exactly 0 it's 0/0.
- **Continuity:** you can draw the graph **without lifting your pen** — no jumps or holes.
- **Derivative:** the **slope** at a point = how fast the output changes when you nudge the input a tiny bit.
  `f'(x) = lim (h→0) [f(x+h) − f(x)] / h`

Common rules:
| Function | Derivative |
|---|---|
| xⁿ | n·xⁿ⁻¹ |
| eˣ | eˣ |
| ln x | 1/x |
| sigmoid σ(x) | σ(x)(1 − σ(x)) |
| **Chain rule** f(g(x)) | f'(g(x)) · g'(x) |

**Example:** `f(x) = x²` → `f'(x) = 2x`. At x = 3 the slope is 6: if x goes from 3 to 3.01, f goes up by about 0.06.

```python
def numerical_derivative(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)
print(numerical_derivative(lambda x: x**2, 3))   # ~6.0
```

**Why it matters:** the derivative of the **loss** tells you which way to move each weight to reduce error. The **chain rule = backpropagation**: a network is functions inside functions, so gradients are multiplied layer by layer. Non-differentiable points (like ReLU at 0) and vanishing derivatives (sigmoid saturating) explain real training problems.

**Remember it:** *"Derivative = slope = sensitivity. Chain rule = multiply the slopes along the chain."*

**Read more:**
- 🎥 [3Blue1Brown — Essence of Calculus](https://www.3blue1brown.com/topics/calculus)
- 🎥 [Khan Academy — Calculus 1](https://www.khanacademy.org/math/calculus-1)
- 📄 [Derivative (Wikipedia)](https://en.wikipedia.org/wiki/Derivative) · [Chain rule (Wikipedia)](https://en.wikipedia.org/wiki/Chain_rule)
- 🎥 [3Blue1Brown — Neural networks: backpropagation calculus](https://www.3blue1brown.com/topics/neural-networks)
- 🎥 Andrej Karpathy — "The spelled-out intro to neural networks and backpropagation: building micrograd" (YouTube) — derivatives in code

---

## 2. Integration

**What it is (simple):** the **opposite of differentiation**, and a way to compute the **area under a curve** by adding infinitely many thin slices.
- `∫ 2x dx = x² + C`
- Definite integral `∫ₐᵇ f(x) dx` = area between a and b.

**Example:** a car's speed graph over time → the area under it = distance travelled. Speed 60 km/h for 2 hours → area = 120 km.

```python
import numpy as np
dx = 1e-5
x = np.arange(0, 1, dx)
print(np.sum(x**2) * dx)   # ≈ 0.3333 — add up thin slices (exact answer 1/3)
```

**Why it matters:** **probability** — the area under a probability density curve = probability (total area = 1). Expected values are integrals. **ROC-AUC** is literally the area under the ROC curve. Cumulative distribution functions (CDF) are integrals of densities.

**Remember it:** *"Derivative = slope. Integral = area = running total."*

**Read more:**
- 🎥 [3Blue1Brown — Essence of Calculus ("Integration and the fundamental theorem")](https://www.3blue1brown.com/topics/calculus)
- 📄 [Integral (Wikipedia)](https://en.wikipedia.org/wiki/Integral)
- 📄 [Paul's Online Math Notes — Calculus I & II](https://tutorial.math.lamar.edu/)

---

## 3. Partial derivatives (and the gradient)

**What it is (simple):** when a function has **many inputs** (like a loss with millions of weights), a **partial derivative** measures how the output changes when you nudge **one** input and keep the others fixed.

The **gradient** ∇f is the vector of all partial derivatives. It points in the direction of **steepest increase**. So to minimise, step the **opposite** way:

`w_new = w − learning_rate × ∇Loss(w)`   ← **gradient descent**

**Example:** `f(x, y) = x² + 3y`
- ∂f/∂x = 2x, ∂f/∂y = 3 → gradient at (1, 2) = [2, 3]

```python
# Gradient descent on f(w) = (w - 4)^2, minimum at w = 4
w, lr = 0.0, 0.1
for _ in range(100):
    grad = 2 * (w - 4)
    w -= lr * grad
print(round(w, 4))   # 4.0
```

**Why it matters:** this is **the** learning algorithm of deep learning (SGD, Adam are variants). Learning rate too high → diverges, too low → slow. PyTorch's `loss.backward()` computes all partial derivatives automatically (autograd).

**Remember it:** *"Gradient = arrow uphill. Learning = walk downhill in small steps."*

**Read more:**
- 🎥 [Khan Academy — Multivariable calculus (partial derivatives, gradient)](https://www.khanacademy.org/math/multivariable-calculus)
- 📄 [Partial derivative (Wikipedia)](https://en.wikipedia.org/wiki/Partial_derivative) · [Gradient (Wikipedia)](https://en.wikipedia.org/wiki/Gradient) · [Gradient descent (Wikipedia)](https://en.wikipedia.org/wiki/Gradient_descent)
- 📘 [*Mathematics for Machine Learning*, chapter 5 "Vector Calculus" and 7 "Continuous Optimization"](https://mml-book.github.io/)
- 📄 [PyTorch autograd tutorial](https://pytorch.org/tutorials/beginner/blitz/autograd_tutorial.html)

---

## 4. Differential equations

**What it is (simple):** an equation that links a function with **its own rate of change**. Instead of "what is y?", it says "how does y change?", and you solve for y.

**Example:** population grows in proportion to its size: `dP/dt = k·P` → solution `P(t) = P₀·eᵏᵗ` (exponential growth). Same shape describes compound interest and radioactive decay (with negative k).

```python
# Simulate dP/dt = 0.1*P with small steps (Euler's method)
P, dt = 100.0, 0.01
for _ in range(int(10 / dt)):
    P += 0.1 * P * dt
print(round(P, 1))   # ≈ 271.7  (exact: 100*e^1 ≈ 271.8)
```

**Why it matters:** simulations (physics, epidemiology, finance). In AI: **diffusion models** (image generation) and **neural ODEs** are built on (stochastic) differential equations, and gradient descent itself can be seen as a discrete step of a differential equation. Good to understand the idea; deep solving techniques are rarely needed for AI engineer interviews.

**Remember it:** *"Differential equation = a rule for change. Solve it to get the path."*

**Read more:**
- 📄 [Differential equation (Wikipedia)](https://en.wikipedia.org/wiki/Differential_equation)
- 🎥 [Khan Academy — Differential equations](https://www.khanacademy.org/math/differential-equations)
- 🎥 3Blue1Brown — "Differential equations" series (search on YouTube)
- 📄 [Euler method (Wikipedia)](https://en.wikipedia.org/wiki/Euler_method)

---

## 📚 Whole-chapter resources
| Type | Resource | Why |
|---|---|---|
| 🎥 Free | [3Blue1Brown — Essence of Calculus](https://www.3blue1brown.com/topics/calculus) | Intuition first (~3 hours) |
| 🎥 Free | [3Blue1Brown — Neural Networks series](https://www.3blue1brown.com/topics/neural-networks) | Calculus applied to learning |
| 🎥 Free | [Khan Academy — Calculus 1](https://www.khanacademy.org/math/calculus-1) · [Multivariable](https://www.khanacademy.org/math/multivariable-calculus) | Step-by-step practice |
| 📘 Free | [*Mathematics for Machine Learning*](https://mml-book.github.io/) | Vector calculus + optimisation for ML |
| 📄 Free | [Paul's Online Math Notes](https://tutorial.math.lamar.edu/) | Clear worked examples and cheat sheets |
| 💻 Do it | Build micrograd with Karpathy (YouTube "Zero to Hero") | The best way to *feel* backprop |

## ✅ Self-check
1. What is the derivative of `3x² + 2x`?
2. Explain in one line why the chain rule is needed for backpropagation.
3. In gradient descent, why do we subtract the gradient instead of adding it?
4. What does the area under a probability density curve between a and b mean?
5. What happens if the learning rate is too large?
