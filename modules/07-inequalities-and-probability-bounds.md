# Module 7: Inequalities and Probability Bounds

> **Big Picture:** Professionals often can't compute exact probabilities — the distribution is unknown, too complicated, or both. Instead they **bound** the probability: "whatever the exact distribution, the chance of being far from the mean is at most $1/9$." Inequalities like Markov and Chebyshev need only the mean (and variance). Concentration inequalities like Chernoff and Hoeffding turn sums of many variables into sharp, exponentially-small tail bounds. This is the toolkit of randomized algorithms, machine learning, and high-dimensional probability.

---

## 7.1 The Union Bound (Boole's Inequality)

The most basic bound:
$$\boxed{P\left(\bigcup_{i=1}^n A_i\right) \le \sum_{i=1}^n P(A_i)}$$

Equality only if the events are disjoint. The union bound is usually loose, but it needs *no assumptions* and is used constantly as a first step.

> **Example.** A system has 100 components, each failing with probability at most 0.001. Probability that *any* fails ≤ $100 \times 0.001 = 0.1$.

---

## 7.2 Markov Inequality

Uses only the mean (or any non-negative quantity). For any non-negative random variable $X$ with $E[X] = \mu$ and any $a > 0$:

$$\boxed{P(X \ge a) \le \frac{\mu}{a}}$$

> **Example.** $X$ = daily demand, $E[X] = 20$. $P(X \ge 100) \le \frac{20}{100} = 0.2$. No distributional assumptions beyond non-negativity!

**Generalized (for any increasing non-negative $g$):** $P(g(X) \ge a) \le \frac{E[g(X)]}{a}$.

> **Proof sketch.** $E[X] = E[X \cdot 1_{X \ge a}] + E[X \cdot 1_{X<a}] \ge a \cdot P(X \ge a) + 0$.

---

## 7.3 Chebyshev Inequality

Uses the mean *and* variance. For any RV $X$ with mean $\mu$, finite variance $\sigma^2$, any $k > 0$:

$$\boxed{P(|X - \mu| \ge k\sigma) \le \frac{1}{k^2}} \qquad \text{or} \qquad P(|X - \mu| \ge a) \le \frac{\sigma^2}{a^2}$$

> **Example.** Heights, mean 170 cm, $\sigma = 5$ cm. The probability a random person is at least 3σ (15 cm) from the mean is at most $\frac{1}{9} \approx 0.111$. If the distribution were normal, the true value would be ≈ 0.003 — Chebyshev is safe but loose.

**Derivation:** Apply Markov to $Y = (X-\mu)^2 \ge 0$ with $a = k^2\sigma^2$:
$$P((X-\mu)^2 \ge k^2\sigma^2) \le \frac{E[(X-\mu)^2]}{k^2\sigma^2} = \frac{1}{k^2}$$

**Why it's used:** it's the *only* inequality that works for general $X$ with unknown distribution, and it's the engine of the Weak Law of Large Numbers (Module 9).

---

## 7.4 Chernoff Bounds

Chernoff bounds use the **moment generating function** (Module 8) to get *exponential* tails. The trick: apply Markov to $e^{tX}$ for a free parameter $t > 0$ and optimize over $t$.

$$P(X \ge a) = P(e^{tX} \ge e^{ta}) \le \frac{E[e^{tX}]}{e^{ta}} = e^{-ta} M_X(t)$$

Optimize over $t$ to get the tightest bound. For sums of independent variables, this gives beautifully sharp results.

> **Example (Bernoulli).** $X_1, \ldots, X_n$ i.i.d. Bernoulli($p$), $S_n = \sum X_i$, $\mu = np$.
>
> **Upper tail:**
> $$P(S_n \ge (1+\delta)\mu) \le \exp\left(-\frac{\delta^2}{2+\delta}\,\mu\right) \qquad \text{for } \delta > 0$$
>
> **Simpler version** (often quoted): for $0 < \delta \le 1$,
> $$P(S_n \ge (1+\delta)\mu) \le e^{-\delta^2 \mu / 3}$$
>
> **Lower tail:** $P(S_n \le (1-\delta)\mu) \le e^{-\delta^2 \mu / 2}$.
>
> *The key qualitative message:* **tail probability decays exponentially in $\mu = np$.** Far more powerful than Chebyshev's $\frac{1}{k^2}$.

---

## 7.5 Hoeffding Inequality

For **bounded** independent variables, no distributional details needed. Let $X_1, \ldots, X_n$ independent with $a_i \le X_i \le b_i$, and $\bar{X} = \frac{1}{n}\sum X_i$, $\mu = E[\bar{X}]$:

$$P\left(|\bar{X} - \mu| \ge t\right) \le 2 \exp\left(-\frac{2 n^2 t^2}{\sum_{i=1}^n (b_i - a_i)^2}\right)$$

**Special case (Bernoulli, $X_i \in \{0,1\}$):**
$$P\left(|\bar{X} - \mu| \ge t\right) \le 2 e^{-2 n t^2}$$

> **Example.** Polling: estimate the fraction $p$ who support a policy from $n = 1000$ samples. The error bound: $P(|\bar{X} - p| \ge 0.03) \le 2 e^{-2(1000)(0.0009)} = 2 e^{-1.8} \approx 0.33$. With $n = 4000$: $2 e^{-7.2} \approx 0.0015$. **Sample size 4000 gives a 3% margin at ~99.85% confidence.** This is exactly how poll margins work.

**Sharpness:** Hoeffding is tight for the range, loose for the variance — Bernstein (next) exploits variance information.

---

## 7.6 Bernstein Inequality

Bernstein improves on Hoeffding when the variables are *well-behaved* (bounded + variance known). For independent zero-mean $X_i$ with $|X_i| \le c$ and $\sigma_i^2 = \operatorname{Var}(X_i)$, $S_n = \sum X_i$, $\sigma^2 = \sum \sigma_i^2$:

$$P(|S_n| \ge t) \le 2\exp\left(-\frac{t^2/2}{\sigma^2 + ct/3}\right)$$

**Qualitative behavior:**
- Small $t$ (below $\sigma^2/c$): Gaussian-type rate $e^{-t^2/(2\sigma^2)}$.
- Large $t$: Poisson-type rate $e^{-3t/(2c)}$.

This matches the true behavior of sums much better than Hoeffding's always-Gaussian rate.

---

## 7.7 McDiarmid's Inequality

Extends Hoeffding to *functions of independent variables*. Let $f$ be a function of $n$ independent variables with the **bounded differences property** — changing coordinate $i$ changes $f$ by at most $c_i$:

$$|f(x_1,\ldots,x_i,\ldots,x_n) - f(x_1,\ldots,x_i',\ldots,x_n)| \le c_i$$

Then for $Z = f(X_1,\ldots,X_n)$:
$$P(Z - E[Z] \ge t) \le \exp\left(-\frac{2t^2}{\sum_i c_i^2}\right)$$

> **Example.** $f$ = number of empty bins when $n$ balls are thrown randomly into $n$ bins. Changing one ball's bin changes $f$ by at most 1, so $\sum c_i^2 = n$:
> $$P(|Z - E[Z]| \ge t) \le 2e^{-2t^2/n}$$
> This kind of result powers the analysis of randomized algorithms and load-balancing arguments.

---

## 7.8 Jensen's Inequality

For a **convex** function $g$:
$$g(E[X]) \le E[g(X)]$$
For a **concave** function $g$:
$$g(E[X]) \ge E[g(X)]$$

> **Examples:**
> - $g(x) = x^2$ convex: $(E[X])^2 \le E[X^2]$ — hence variance ≥ 0.
> - $g(x) = 1/x$ convex for $x>0$: $\frac{1}{E[X]} \le E[\frac1X]$.
> - $g(x) = \ln x$ concave: $\ln E[X] \ge E[\ln X]$ — used in finance (geometric vs arithmetic mean) and in deriving the ELBO (Module 14).

**Proof idea (discrete):** $g$ convex means $g(\lambda x + (1-\lambda)y) \le \lambda g(x) + (1-\lambda) g(y)$; iterate over the mixture defining $E[X]$.

---

## 7.9 Cauchy–Schwarz Inequality

$$E[XY] \le \sqrt{E[X^2]\,E[Y^2]}$$

Or in probability terms:
$$|E[XY]| \le \sqrt{E[X^2]}\sqrt{E[Y^2]}$$

**Consequence:** $|\operatorname{Cov}(X,Y)| \le \sigma_X \sigma_Y$, i.e., $|\rho| \le 1$ (Module 6). Also the full version:
$$E[X^2] E[Y^2] - E[XY]^2 = E[(aX - Y)^2] \ge 0 \text{ for the right } a$$

**Other famous forms:** $\sum a_i b_i \le \sqrt{\sum a_i^2}\sqrt{\sum b_i^2}$ (finite sums) and $\left(\int fg\right)^2 \le \left(\int f^2\right)\left(\int g^2\right)$ (integrals).

---

## 7.10 Hölder's Inequality

Generalizes Cauchy–Schwarz. For conjugate exponents $\frac1p + \frac1q = 1$ ($p, q > 1$):

$$E[|XY|] \le \left(E[|X|^p]\right)^{1/p} \left(E[|Y|^q]\right)^{1/q}$$

- $p = q = 2$ gives Cauchy–Schwarz.
- **Uses:** proves Lyapunov inequality ($E[|X|^r]^{1/r}$ increasing in $r$), links between $L^p$ spaces (Module 10).

---

## 7.11 Minkowski Inequality

The triangle inequality for $L^p$ norms. For $p \ge 1$:

$$\left(E[|X + Y|^p]\right)^{1/p} \le \left(E[|X|^p]\right)^{1/p} + \left(E[|Y|^p]\right)^{1/p}$$

I.e., $\|X + Y\|_p \le \|X\|_p + \|Y\|_p$. This is what makes $L^p$ a *normed space* (Module 10) and underlies metric arguments in functional-analysis-flavored probability.

---

## 7.12 Paley–Zygmund Inequality

The "anti-concentration" bound — a *lower* bound on tail probability for non-negative variables:

$$P(X \ge \theta E[X]) \ge (1-\theta)^2 \frac{E[X]^2}{E[X^2]}, \qquad 0 < \theta < 1$$

**Why it matters:** concentration inequalities give upper bounds on tails; Paley–Zygmund gives *lower* bounds. It's the key to the Second Moment Method in random graph theory (Module 16).

> **Example.** $X$ = number of triangles in a random graph. If $E[X]^2$ is close to $E[X^2]$, then $P(X > 0)$ is not tiny — a "second moment" argument.

---

## 7.13 Borel–Cantelli Lemmas

These connect probabilities of infinitely many events to *almost sure* events (Module 9).

**First Lemma.** If $\sum_{n=1}^{\infty} P(A_n) < \infty$, then infinitely many $A_n$ occur with probability 0:
$$P\left(\limsup_n A_n\right) = 0$$
(Here $\limsup A_n$ = "infinitely often" = $\bigcap_N \bigcup_{n\ge N} A_n$.)

**Second Lemma.** If $A_n$ are independent and $\sum_n P(A_n) = \infty$, then
$$P(\text{infinitely many } A_n) = 1$$

> **Example.** $A_n$ = "roll a 6 on roll $n$ of a fair die". $\sum P(A_n) = \sum \frac16 = \infty$, independent → with probability 1, you'll see infinitely many 6s if you roll forever.

**Application:** the Strong Law of Large Numbers and LLN-type convergence proofs (Module 9) rest on Borel–Cantelli.

---

## 7.14 Which Bound to Use — Decision Table

| Situation | Use |
|---|---|
| Only the mean, non-negative $X$ | Markov |
| Mean + variance, any $X$ | Chebyshev |
| Sum of independent Bernoullis/bounded vars, want exponential | Hoeffding |
| Bounded + variance known, want tighter | Bernstein |
| Function of independent variables with bounded differences | McDiarmid |
| Want exponential for general sums | Chernoff (via MGF) |
| Convex/concave expectations | Jensen |
| Products / correlation | Cauchy–Schwarz, Hölder |
| Norms of sums | Minkowski |
| Lower bound on tail | Paley–Zygmund |
| Almost-sure / infinite events | Borel–Cantelli |

**Rule of thumb on tightness:** Markov < Chebyshev < Bernstein/Hoeffding/Chernoff (when applicable). Exponentials beat polynomials for large deviations.

---

## 7.15 Worked Problems

**Problem 1.** $X \ge 0$, $E[X] = 10$. Bound $P(X \ge 50)$.
- Markov: $P(X \ge 50) \le \frac{10}{50} = 0.2$.

**Problem 2.** $X$ has mean 10, variance 16. Bound $P(|X - 10| \ge 8)$.
- Chebyshev with $a = 8$: $P \le \frac{16}{64} = 0.25$.

**Problem 3.** 100 fair coins. Use Hoeffding to bound $P(|\bar{X} - 0.5| \ge 0.1)$.
- $2 e^{-2(100)(0.01)} = 2 e^{-2} \approx 0.271$. (True value ≈ 0.046 — Hoeffding is safe, if loose, at small $n$.)

**Problem 4.** Show Markov implies Chebyshev.
- Apply Markov to $(X-\mu)^2$: $P((X-\mu)^2 \ge a^2) \le \frac{E[(X-\mu)^2]}{a^2} = \frac{\sigma^2}{a^2}$. ✓

**Problem 5.** Union bound: 50,000 lottery tickets each win with prob $10^{-6}$. $P(\text{at least one wins}) \le 50{,}000 \times 10^{-6} = 0.05$. (Independence would give the sharper $1 - (1-10^{-6})^{50000} \approx 0.0488$.)

---

## 7.16 Common Beginner Mistakes

1. **Applying Markov to variables that can be negative** — Markov needs $X \ge 0$ (or $g$ non-negative).
2. **Forgetting the absolute value in Chebyshev** — it's $|X - \mu|$, a two-sided bound.
3. **Using union bound when you want a sharp answer** — it's a *bound*, often loose.
4. **Dropping the independence assumption** in Hoeffding/Bernstein — they need independence.
5. **Optimizing Chernoff incorrectly** — always minimize over $t$.
6. **Confusing upper bounds with exact probabilities** — bounds are for worst-case guarantees.

---

## 7.17 Key Takeaways

- Markov: $P(X \ge a) \le E[X]/a$ (needs $X \ge 0$).
- Chebyshev: $P(|X-\mu| \ge a) \le \sigma^2/a^2$ (needs variance).
- Chernoff/Hoeffding/Bernstein: exponential bounds for sums of independent variables; the tail decays like $e^{-cn}$.
- McDiarmid: bounded differences ⇒ concentration of functions.
- Jensen, Cauchy–Schwarz, Hölder, Minkowski: universal inequalities with wide reach.
- Paley–Zygmund: lower bounds (second moment method).
- Borel–Cantelli: infinite-events → almost-sure statements.

**Next:** Module 8 — Generating functions: the algebraic superpower.
