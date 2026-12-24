# G. Probability and Statistics — Notes in Simple English

> **What this chapter is about:** measuring uncertainty and learning from data. Every ML model outputs probabilities, LLMs pick the next token from a probability distribution, and A/B tests and model evaluation are statistics. As a data scientist you know much of this already — use these notes to **formalise and explain it clearly** in interviews.

[⬅ Back to index](1.md)

---

## 1. Probability theory (basics)

**What it is (simple):** probability = how likely something is, from 0 (impossible) to 1 (certain).
`P(event) = favourable outcomes / total outcomes` (when all outcomes are equally likely).

Key rules:
- **Complement:** `P(not A) = 1 − P(A)`
- **OR (addition):** `P(A or B) = P(A) + P(B) − P(A and B)` (inclusion-exclusion again!)
- **AND (independent events):** `P(A and B) = P(A) × P(B)`
- **Conditional:** `P(A | B) = P(A and B) / P(B)` → "probability of A **given** B happened"
- **Expected value:** the long-run average. `E[X] = Σ x · P(x)`

**Example:** roll a die. P(6) = 1/6. P(at least one 6 in 4 rolls) = 1 − (5/6)⁴ ≈ 0.52. Expected value of one roll = (1+2+3+4+5+6)/6 = 3.5.

```python
import random
trials = 100_000
hits = sum(any(random.randint(1, 6) == 6 for _ in range(4)) for _ in range(trials))
print(hits / trials)    # ≈ 0.52 — simulation agrees with the formula
```

**Why it matters:** "at least one" problems (use the complement), randomized algorithms (reservoir sampling, random pivots), A/B testing, and LLM sampling. Interview classics: "Implement Rand10() using Rand7()".

**Remember it:** *"'At least one' → 1 minus 'none'. 'Given' → shrink the world to B."*

**Read more:**
- 🎥 [Seeing Theory — interactive probability (Brown University)](https://seeing-theory.brown.edu/)
- 🎥 [Khan Academy — Statistics and probability](https://www.khanacademy.org/math/statistics-probability)
- 📄 [Probability theory (Wikipedia)](https://en.wikipedia.org/wiki/Probability_theory) · [Conditional probability](https://en.wikipedia.org/wiki/Conditional_probability) · [Expected value](https://en.wikipedia.org/wiki/Expected_value)
- 📘 [MIT MCS book — "Probability" part (free)](https://courses.csail.mit.edu/6.042/spring18/mcs.pdf)
- 💻 Practice: [Implement Rand10() Using Rand7()](https://leetcode.com/problems/implement-rand10-using-rand7/) · [Linked List Random Node](https://leetcode.com/problems/linked-list-random-node/) (reservoir sampling) · [Knight Probability in Chessboard](https://leetcode.com/problems/knight-probability-in-chessboard/)

---

## 2. Bayes' theorem

**What it is (simple):** how to **update a belief when you get new evidence**.

`P(A | B) = P(B | A) × P(A) / P(B)`

- `P(A)` = **prior** (belief before evidence)
- `P(B | A)` = **likelihood** (how likely the evidence is if A is true)
- `P(A | B)` = **posterior** (updated belief)

**Example (the classic medical test):** a disease affects 1% of people. A test catches 99% of sick people, but also wrongly flags 5% of healthy people. You test positive — chance you're actually sick?
```
P(sick | +) = 0.99 × 0.01 / (0.99 × 0.01 + 0.05 × 0.99) ≈ 0.167  → only ~17%!
```
Because the disease is rare, most positives are false alarms. This is the **base rate** effect.

```python
prior, sens, false_pos = 0.01, 0.99, 0.05
posterior = sens * prior / (sens * prior + false_pos * (1 - prior))
print(round(posterior, 3))   # 0.167
```

**Why it matters:** **Naive Bayes** spam filters, understanding **precision vs recall** on imbalanced data (fraud, rare diseases — very relevant to healthcare/Optum work), Bayesian A/B testing, and explaining why accuracy is misleading on rare classes.

**Remember it:** *"Posterior = likelihood × prior, then normalise. Rare things stay rare even after a positive test."*

**Read more:**
- 🎥 3Blue1Brown — "Bayes theorem, the geometry of changing beliefs" (YouTube)
- 📄 [Bayes' theorem (Wikipedia)](https://en.wikipedia.org/wiki/Bayes%27_theorem) · [Base rate fallacy](https://en.wikipedia.org/wiki/Base_rate_fallacy)
- 📘 [*Think Bayes* — Allen Downey (free book, Python)](https://greenteapress.com/wp/think-bayes/)
- 🎥 [StatQuest — Naive Bayes (YouTube)](https://www.youtube.com/@statquest)

---

## 3. Probability distributions

**What it is (simple):** a description of **all possible values and how likely each is**.

| Distribution | Type | Describes | Example |
|---|---|---|---|
| **Bernoulli** | discrete | one yes/no trial | one click / no click |
| **Binomial** | discrete | number of successes in n trials | clicks out of 1,000 impressions |
| **Poisson** | discrete | count of events in a time window | API requests per second |
| **Uniform** | either | all values equally likely | `random.random()` |
| **Normal (Gaussian)** | continuous | bell curve around a mean | heights, measurement errors, weight initialisation |
| **Exponential** | continuous | time between events | time until next request |
| **Categorical** | discrete | one of K classes | **LLM next-token distribution** (softmax output) |

**Normal distribution 68-95-99.7 rule:** about 68% of values are within 1 standard deviation of the mean, 95% within 2, 99.7% within 3.

**Example:**
```python
import numpy as np
x = np.random.normal(loc=170, scale=10, size=100_000)   # heights in cm
print(np.mean(np.abs(x - 170) < 10))                    # ≈ 0.68
```

**Why it matters:** choosing loss functions (cross-entropy assumes categorical, MSE assumes normal errors), capacity planning (Poisson arrivals), LLM sampling (temperature reshapes the categorical distribution), anomaly detection (points beyond 3σ).

**Remember it:** *"Count of yes in n tries → Binomial. Events per minute → Poisson. Natural measurements → Normal. Pick-one-of-K → Categorical."*

**Read more:**
- 📄 [Probability distribution (Wikipedia)](https://en.wikipedia.org/wiki/Probability_distribution) · [Normal distribution](https://en.wikipedia.org/wiki/Normal_distribution) · [Poisson distribution](https://en.wikipedia.org/wiki/Poisson_distribution)
- 🎥 [Seeing Theory — Probability distributions chapter](https://seeing-theory.brown.edu/)
- 📄 [SciPy stats docs (all distributions in Python)](https://docs.scipy.org/doc/scipy/reference/stats.html)
- 📄 [Softmax function (Wikipedia)](https://en.wikipedia.org/wiki/Softmax_function)

---

## 4. Descriptive statistics

**What it is (simple):** numbers that **summarise** a dataset.
- **Centre:** mean (average), median (middle value), mode (most common)
- **Spread:** range, variance, standard deviation (σ = typical distance from the mean), IQR (middle 50%)
- **Shape:** skewness (lopsided?), outliers
- **Relationship:** correlation (−1 to +1) — **correlation is not causation**

**Example:** salaries ₹10L, 12L, 11L, 13L, ₹2Cr. Mean ≈ ₹49L (pulled up by one outlier), median = ₹12L (much more honest). → **Use the median for skewed data** like salaries, latency and house prices.

```python
import numpy as np
s = np.array([10, 12, 11, 13, 200])
print(s.mean(), np.median(s), round(s.std(), 1))   # 49.2 12.0 75.4
```

**Why it matters:** EDA, monitoring (p50/p95/p99 latency are percentiles, not means), data drift detection, and explaining results to stakeholders.

**Remember it:** *"Mean is pulled by outliers; median isn't. Always report spread with the centre."*

**Read more:**
- 📄 [Descriptive statistics (Wikipedia)](https://en.wikipedia.org/wiki/Descriptive_statistics)
- 📘 [*OpenIntro Statistics* (free book)](https://www.openintro.org/book/os/)
- 📘 [*Think Stats* — Allen Downey (free, Python)](https://greenteapress.com/wp/think-stats-2e/)
- 🎥 [Khan Academy — Statistics and probability](https://www.khanacademy.org/math/statistics-probability)

---

## 5. Sampling

**What it is (simple):** studying a **small subset** (sample) to learn about the **whole group** (population), because measuring everyone is too costly.
- **Random sampling:** everyone has an equal chance → unbiased.
- **Stratified sampling:** sample from each subgroup in proportion (e.g. keep the same fraud/non-fraud ratio in train and test → `stratify=y`).
- **Bias:** a sample that doesn't represent the population (e.g. surveying only app users about app satisfaction).
- **Central Limit Theorem (CLT):** averages of large enough samples are approximately **normally distributed**, whatever the original data looks like. This is why confidence intervals and many tests work.
- **Bootstrap:** resample your own data with replacement many times to estimate uncertainty.

**Example:**
```python
from sklearn.model_selection import train_test_split
# keeps class balance the same in train and test:
# X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
```

**Why it matters:** train/test splits, building **LLM evaluation sets** (they must represent real user queries, not just easy ones), A/B test design, reservoir sampling for streams, negative sampling in recommenders/embeddings.

**Remember it:** *"A biased sample gives a confident wrong answer. Random + big enough → CLT protects you."*

**Read more:**
- 📄 [Sampling (statistics) — Wikipedia](https://en.wikipedia.org/wiki/Sampling_(statistics)) · [Central limit theorem](https://en.wikipedia.org/wiki/Central_limit_theorem) · [Bootstrapping](https://en.wikipedia.org/wiki/Bootstrapping_(statistics))
- 🎥 [StatQuest — Central Limit Theorem, Bootstrapping (YouTube)](https://www.youtube.com/@statquest)
- 📄 [Reservoir sampling (Wikipedia)](https://en.wikipedia.org/wiki/Reservoir_sampling)

---

## 6. Hypothesis testing

**What it is (simple):** a method to decide if an effect is **real or just random luck**.
1. **Null hypothesis H₀:** "no difference" (new model = old model).
2. **Alternative H₁:** "there is a difference".
3. Compute the **p-value** = probability of seeing results at least this extreme **if H₀ were true**.
4. If p < 0.05 (common threshold α), reject H₀.

Errors:
- **Type I (false positive):** you say "it works" but it doesn't (probability α).
- **Type II (false negative):** you miss a real effect. **Power** = 1 − P(Type II); bigger samples → more power.

Common tests: **t-test** (compare two means), **chi-square** (compare proportions/categories), **z-test for proportions** (conversion rates in A/B tests).

**Example:** new recommendation model: click rate 5.3% vs old 5.0% on 20,000 users each. Is it real? Run a two-proportion z-test; if p < 0.05, ship it.

```python
from statsmodels.stats.proportion import proportions_ztest
stat, p = proportions_ztest(count=[1060, 1000], nobs=[20000, 20000])
print(round(p, 3))   # ≈ 0.17 → not significant; need more data or a bigger effect
```

**Why it matters:** **A/B testing** models and prompts in production, deciding if an eval improvement is real or noise, avoiding "p-hacking" (testing many things until one looks significant).

**Remember it:** *"p-value = how surprising the data is if nothing changed. Small p → something probably changed."* A p-value is **not** "the probability the hypothesis is true".

**Read more:**
- 📄 [Statistical hypothesis testing (Wikipedia)](https://en.wikipedia.org/wiki/Statistical_hypothesis_testing) · [p-value](https://en.wikipedia.org/wiki/P-value)
- 🎥 [StatQuest — Hypothesis testing and p-values (YouTube)](https://www.youtube.com/@statquest)
- 📘 [*OpenIntro Statistics* — inference chapters (free)](https://www.openintro.org/book/os/)
- 📘 *Trustworthy Online Controlled Experiments* — Kohavi, Tang, Xu (the A/B testing book used at Microsoft, Google, LinkedIn)
- 📄 [statsmodels docs](https://www.statsmodels.org/stable/index.html)

---

## 7. Regression analysis

**What it is (simple):** modelling the relationship between inputs (features) and an output.
- **Linear regression:** predict a number. `y = w₁x₁ + w₂x₂ + … + b`. Fit by minimising squared error (closed form or gradient descent).
- **Logistic regression:** predict a probability (0-1) for a yes/no outcome, using the sigmoid. Despite the name, it's a **classifier**.
- **Key metrics:** R² (how much variance is explained), RMSE/MAE (typical error); for logistic: log loss, AUC.
- **Assumptions (linear):** linear relationship, independent errors, constant variance, no strong multicollinearity.
- **Regularisation:** L2 (Ridge) shrinks weights, L1 (Lasso) can set weights to zero (feature selection).

**Example:**
```python
import numpy as np
from sklearn.linear_model import LinearRegression
X = np.array([[1], [2], [3], [4]]); y = np.array([3, 5, 7, 9])   # y = 2x + 1
m = LinearRegression().fit(X, y)
print(m.coef_, m.intercept_)   # [2.] 1.0
```

**Why it matters:** the simplest strong baseline in any ML system design answer ("start with logistic regression, then try GBM / deep models"). A neural network's last layer is a linear/logistic regression on learned features. Interviewers often ask you to implement logistic regression in NumPy (see folder 28).

**Remember it:** *"Linear → predicts a number. Logistic → predicts a probability. Always start with a simple baseline."*

**Read more:**
- 📄 [Regression analysis (Wikipedia)](https://en.wikipedia.org/wiki/Regression_analysis) · [Linear regression](https://en.wikipedia.org/wiki/Linear_regression) · [Logistic regression](https://en.wikipedia.org/wiki/Logistic_regression)
- 📘 [*An Introduction to Statistical Learning* (ISLR / ISLP, free book with Python labs)](https://www.statlearning.com/) — chapters 3-4
- 🎥 [StatQuest — Linear and Logistic Regression (YouTube)](https://www.youtube.com/@statquest)
- 📄 [scikit-learn — Linear models](https://scikit-learn.org/stable/modules/linear_model.html)

---

## 📚 Whole-chapter resources
| Type | Resource | Why |
|---|---|---|
| 🎥 Free | [StatQuest with Josh Starmer](https://www.youtube.com/@statquest) | The clearest stats/ML explanations, short videos |
| 🎥 Free | [Seeing Theory](https://seeing-theory.brown.edu/) | Interactive visual probability |
| 📘 Free | [*OpenIntro Statistics*](https://www.openintro.org/book/os/) | Full intro stats textbook |
| 📘 Free | [*ISLR / ISLP*](https://www.statlearning.com/) | Stats → ML bridge, Python labs |
| 📘 Free | [*Think Stats*](https://greenteapress.com/wp/think-stats-2e/) · [*Think Bayes*](https://greenteapress.com/wp/think-bayes/) | Learn stats by coding in Python |
| 📘 Free | [*Mathematics for Machine Learning* ch. 6](https://mml-book.github.io/) | Probability for ML |
| 💻 Practice | [LeetCode Probability and Statistics tag](https://leetcode.com/tag/probability-and-statistics/) | Interview-style |

## ✅ Self-check
1. P(at least one head in 3 coin tosses)?
2. Explain in plain words why a 99% accurate test can still give mostly false positives.
3. Which distribution would you use for "number of support tickets per hour"?
4. Your new prompt improves eval accuracy from 81% to 83% on 100 questions. Is that convincing? What would you do?
5. Why is logistic regression called a classifier even though it has "regression" in its name?
