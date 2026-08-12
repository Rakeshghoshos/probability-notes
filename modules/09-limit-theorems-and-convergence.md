# Module 9: Limit Theorems and Convergence

> **Big Picture:** This is where probability becomes deep. "What happens to averages of many random variables?" The Law of Large Numbers says averages converge to expectations. The Central Limit Theorem says the *fluctuations* of those averages are always (approximately) normal. To state these rigorously, we first need to understand what "converges" even means for random objects — there are several distinct modes, and they don't all mean the same thing. This module is the crown of elementary probability.

---

## 9.1 Why Convergence Matters

We have a sequence $X_1, X_2, \ldots$ of random variables and we want to talk about "$X_n \to X$". But random variables aren't numbers — the sequence $(X_n)$ is a different random function on each sample path. So we need several precise meanings.

---

## 9.2 Modes of Convergence

### (a) Convergence in Distribution (Weak Convergence)
Write $X_n \xrightarrow{d} X$ or $X_n \Rightarrow X$:
$$F_{X_n}(x) \to F_X(x) \quad \text{at every continuity point of } F_X$$

*Interpretation:* the distribution laws become indistinguishable. Used in the CLT.

> **Example.** $X_n \sim \text{Binomial}(n, 0.5)$, $X = $ some limit law. As $n \to \infty$, the standardized binomial converges in distribution to $N(0,1)$.

### (b) Convergence in Probability
$$X_n \xrightarrow{p} X \iff P(|X_n - X| > \varepsilon) \to 0 \quad \forall \varepsilon > 0$$

*Interpretation:* for large $n$, $X_n$ is almost surely near $X$ — but on any given path there may be infinitely many exceptions (they're rare).

### (c) Almost Sure Convergence
$$X_n \xrightarrow{a.s.} X \iff P\left(\lim_{n\to\infty} X_n = X\right) = 1$$

*Interpretation:* on almost every sample path, the sequence actually settles down to $X$. The strongest "pointwise" notion.

> **Example.** $X_n \sim \text{Unif}(0, 1/n)$ (as random variables). Then $X_n \xrightarrow{a.s.} 0$? Yes — since $P(X_n > \varepsilon) = 0$ for $n > 1/\varepsilon$, and paths converge to 0. But if $X_n$ takes value $1/n$ with tiny probability $\frac{1}{n^2}$ and 0 otherwise, it converges in probability but *not* almost surely (infinitely many spikes occur a.s. by Borel–Cantelli II).

### (d) Convergence in $L^p$
$$X_n \xrightarrow{L^p} X \iff E[|X_n - X|^p] \to 0$$

- $L^2$ convergence: mean-square convergence (variance shrinking to 0).
- $L^1$: convergence in expectation.

### (e) Implication Ladder

$$\text{a.s.} \Rightarrow \text{prob} \Rightarrow \text{distribution}$$
$$L^p \Rightarrow \text{prob} \Rightarrow \text{distribution}$$

Converse implications generally **fail**. The classic contrast: convergence in probability says the probability of being wrong is small; almost sure convergence says the *set of paths that keep misbehaving* is null.

---

## 9.3 Law of Large Numbers (LLN)

**Setup:** $X_1, X_2, \ldots$ i.i.d., $E[X_i] = \mu$, sample mean $\bar{X}_n = \frac{X_1 + \cdots + X_n}{n}$.

### Weak Law of Large Numbers (WLLN)
$$\bar{X}_n \xrightarrow{p} \mu \qquad \text{i.e.} \quad P(|\bar{X}_n - \mu| > \varepsilon) \to 0$$

**Proof sketch (finite variance case) via Chebyshev:** $E[\bar{X}_n] = \mu$, $\operatorname{Var}(\bar{X}_n) = \sigma^2/n$. Chebyshev gives $P(|\bar{X}_n - \mu| \ge \varepsilon) \le \frac{\sigma^2}{n\varepsilon^2} \to 0$. ✓

### Strong Law of Large Numbers (SLLN)
$$\bar{X}_n \xrightarrow{a.s.} \mu$$

Path-wise convergence — "the average converges to the mean, almost surely." This is the mathematically honest version of the frequentist interpretation of probability.

> **Example.** Flip a fair coin: the fraction of heads converges to $\frac12$ almost surely. It does *not* mean you'll get exactly half heads, and it does *not* mean a head must "catch up" after a run of tails (gambler's fallacy!). It means the *fraction* tends to $\frac12$.

**Failure example (Cauchy):** no mean ⇒ no LLN. Sample means of Cauchy data wander forever.

---

## 9.4 Central Limit Theorem (CLT)

**The most important theorem in probability.** If $X_1, \ldots, X_n$ are i.i.d. with mean $\mu$ and variance $\sigma^2 > 0$, then as $n \to \infty$:

$$\boxed{\frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}} = \frac{S_n - n\mu}{\sigma\sqrt{n}} \xrightarrow{d} N(0,1)}$$

*Interpretation:* fluctuations around the mean are of order $\sigma/\sqrt{n}$ and are *asymptotically normal*, regardless of the underlying distribution.

**Finite-sample approximation:** for large $n$,
$$\bar{X}_n \approx N\left(\mu, \frac{\sigma^2}{n}\right), \qquad S_n \approx N(n\mu, n\sigma^2)$$

> **Example.** Sum of 1000 uniform(0,1) variables: $E[S] = 500$, $\operatorname{Var}(S) = \frac{1000}{12} \approx 83.33$, $\sigma \approx 9.13$. So $P(S \le 520) \approx \Phi\left(\frac{520-500}{9.13}\right) = \Phi(2.19) \approx 0.986$.

**Why universal?** Any sum of many small independent contributions (measurement error, many small risks, many demand drivers) tends to normality. Rule of thumb: $n \ge 30$ often suffices, but heavy skew or heavy tails demand more.

**Continuity-correction for discrete approximations** (optional): for integer-valued $X$, approximate $P(X = k)$ by $\Phi\left(\frac{k + 0.5 - n\mu}{\sigma\sqrt{n}}\right) - \Phi\left(\frac{k - 0.5 - n\mu}{\sigma\sqrt{n}}\right)$.

---

## 9.5 When Does the CLT Hold? Conditions

The i.i.d. CLT needs only finite variance. For *non-identical* (independent but differently distributed) variables, the Lindeberg and Lyapunov conditions guarantee normality.

### Lindeberg Condition
For independent $X_i$ with $E[X_i] = \mu_i$, variances $\sigma_i^2$, $s_n^2 = \sum \sigma_i^2$:

$$\forall \varepsilon > 0: \quad \frac{1}{s_n^2}\sum_{i=1}^n E\left[(X_i - \mu_i)^2 \mathbb{1}_{|X_i - \mu_i| > \varepsilon s_n}\right] \to 0$$

*Meaning:* no single term contributes an outsized share of the total variance ("no dominant term"). This is essentially *necessary and sufficient* under mild conditions.

### Lyapunov Condition
A simpler sufficient condition: if for some $\delta > 0$,
$$\frac{1}{s_n^{2+\delta}} \sum_{i=1}^n E\left[|X_i - \mu_i|^{2+\delta}\right] \to 0$$
then the CLT holds. Lyapunov ⇒ Lindeberg.

---

## 9.6 Slutsky's Theorem

For sequences with $X_n \xrightarrow{d} X$, $A_n \xrightarrow{p} a$, $B_n \xrightarrow{p} b$ (constants):

$$A_n X_n + B_n \xrightarrow{d} aX + b$$

> **Example.** $T_n = \frac{\bar{X}_n - \mu}{S_n/\sqrt{n}}$, where $S_n$ is the sample standard deviation (which satisfies $S_n \xrightarrow{p} \sigma$). Slutsky + CLT ⇒ $T_n \xrightarrow{d} N(0,1)$. This is *why* $t$-statistics work asymptotically even without normality of the population!

---

## 9.7 The Delta Method

Propagates CLT normality through a smooth function. If $\sqrt{n}(\bar{X}_n - \mu) \xrightarrow{d} N(0, \sigma^2)$ and $g$ is differentiable with $g'(\mu) \neq 0$:

$$\sqrt{n}\big(g(\bar{X}_n) - g(\mu)\big) \xrightarrow{d} N\left(0, \sigma^2 (g'(\mu))^2\right)$$

> **Example (log transform).** Estimate $p$ = fraction of successes. CLT: $\sqrt{n}(\hat{p} - p) \xrightarrow{d} N(0, p(1-p))$. With $g(x) = \ln x$:
> $$\sqrt{n}(\ln \hat{p} - \ln p) \xrightarrow{d} N\left(0, \frac{1-p}{p}\right)$$
> This stabilizes variance and is why logistic regression works on the log-odds scale.

**Multivariate delta method:** replaces $g'(\mu)^2 \sigma^2$ with $\nabla g(\mu)^T \Sigma \nabla g(\mu)$.

---

## 9.8 Law of the Iterated Logarithm (LIL)

The CLT says fluctuations are $O(\sqrt{n})$; the LLN says the normalized average → 0. The LIL pins down the exact limsup scale:

$$\limsup_{n\to\infty} \frac{S_n - n\mu}{\sqrt{2 n \ln\ln n}} = \sigma \quad \text{a.s.}$$

*Meaning:* the walk essentially reaches the $\pm \sqrt{2n\ln\ln n}$ envelope infinitely often but not beyond — the precise frontier of "how far a random walk strays."

---

## 9.9 Stable Distributions

The CLT generalizes to variables without finite variance. A distribution is **stable** if it's the limit of appropriately normalized sums of i.i.d. variables (with infinite variance allowed). The general form is parameterized by a stability index $\alpha \in (0, 2]$:

- $\alpha = 2$: **normal** (the only stable distribution with finite variance).
- $\alpha = 1$: **Cauchy**.
- $\alpha = 1.5$: Lévy; intermediate $\alpha$ are $\alpha$-stable laws with heavy tails ($P(|X| > x) \sim c/x^\alpha$).

**Uses:** finance (asset returns often look like heavy-tailed stable laws), physics, signal processing.

> **Example.** If $X$ is $\alpha$-stable, then $S_n = n^{1/\alpha} X$ in distribution. For Cauchy ($\alpha=1$): sums of $n$ Cauchy variables scale like $n$, not $\sqrt{n}$.

---

## 9.10 Extreme Value Theorem (Fisher–Tippett–Gnedenko)

The CLT is about *averages*; the EVT is about **maxima**. For i.i.d. $X_i$ with suitable regularity, there exist normalizations such that

$$\frac{M_n - b_n}{a_n} \xrightarrow{d} G, \qquad M_n = \max(X_1, \ldots, X_n)$$

where $G$ is one of three families (Module 5, §5.21):

- **Gumbel** (light tails, e.g., exponential, normal).
- **Fréchet** (heavy tails, e.g., Pareto, t).
- **Weibull** (bounded, e.g., uniform).

The **Generalized Extreme Value** distribution unifies them with shape parameter $\xi$.

> **Example.** "What height levee can survive the 100-year storm?" Model the annual maxima of flood levels with a Gumbel fit and extrapolate.

---

## 9.11 Large Deviations Introduction

CLT gives the *typical* scale of fluctuations; **large deviations** describe *exponential-rate* probabilities of atypical events.

**Chernoff-style rate function:** for i.i.d. $X_i$, the probability that $\bar{X}_n$ exceeds $a > \mu$ decays exponentially:
$$P(\bar{X}_n \ge a) \approx e^{-n I(a)}$$

where $I$ is the **rate function** (Legendre transform of the log-MGF):
$$I(a) = \sup_{t} \left[ta - \ln M_X(t)\right]$$

**Cramér's theorem** makes this precise. The rate function is convex, non-negative, zero at $a = \mu$ — "rare events cost exponentially in $n$, with the cost measured by $I$."

> **Example.** Sum of 100 Bernoulli(0.5). $P(S_{100} \ge 70) \approx e^{-100 I(0.7)}$ with $I(0.7) = \sup_t [0.7t - \ln(0.5 + 0.5 e^t)] \approx 0.182$. So $P \approx e^{-18.2} \approx 1.2 \times 10^{-8}$. (Exact: $\sum_{k=70}^{100}\binom{100}{k}/2^{100} \approx 3.9\times10^{-5}$? Actually exact $\approx 3.9\times10^{-5}$ — the rate exponent here should use the refined bound; large deviations give the *exponential order*, and constants matter — always treat $\approx$ as "exponential rate".)

---

## 9.12 Convergence Comparison Summary

| Property | In distribution | In probability | Almost surely | $L^p$ |
|---|---|---|---|---|
| CDF convergence | ✓ (at continuity pts) | implies | implies | — |
| Works with CLT | yes (main use) | secondary | strongest | strongest for moment arguments |
| Ease of proof | CF (continuity theorem) | Chebyshev/Markov | Borel–Cantelli | direct moment bounds |
| Implies LLN type | — | WLLN | SLLN | $L^2$ gives WLLN |

---

## 9.13 Worked Problems

**Problem 1.** 100 i.i.d. uniform(0,1). Approximate $P(S_{100} \le 55)$.
- $E[S] = 50$, $\operatorname{Var}(S) = 100/12$, $\sigma = \sqrt{100/12} = 2.887$.
- $z = (55 - 50)/2.887 = 1.732$, $P \approx \Phi(1.732) \approx 0.958$.

**Problem 2.** A die is rolled 600 times. Approximate $P(\text{number of 1s} \ge 120)$.
- $X \sim \text{Binomial}(600, 1/6)$. $\mu = 100$, $\sigma = \sqrt{600 \cdot \frac16 \cdot \frac56} = \sqrt{83.33} = 9.13$.
- With continuity correction: $z = (120 - 0.5 - 100)/9.13 = 2.14$, $P \approx 1 - \Phi(2.14) \approx 0.016$.

**Problem 3.** Show WLLN from Chebyshev when variance finite (already done in §9.3).

**Problem 4.** Delta method: $X \sim \text{Poisson}(\lambda)$, $\lambda$ large. Approximate distribution of $\sqrt{X}$.
- $\sqrt{n}(\bar X - \lambda) \to N(0, \lambda)$, $g(x) = \sqrt{x}$, $g'(\lambda) = \frac{1}{2\sqrt\lambda}$.
- $\sqrt{n}(\sqrt{\bar X} - \sqrt\lambda) \to N(0, \lambda \cdot \frac{1}{4\lambda}) = N(0, \frac14)$. The variance-stabilizing transform for Poisson is the square root!

**Problem 5.** Show CLT via CF (skeleton) — see Module 8, §8.9.

---

## 9.14 Common Beginner Mistakes

1. **Thinking the LLN "fixes" runs** — gambler's fallacy; independence means past doesn't change future.
2. **Claiming "converges" without specifying the mode** — a.s. vs probability vs distribution differ.
3. **Applying CLT without finite variance** — Cauchy has no CLT in the usual form.
4. **Ignoring the $1/\sqrt{n}$ scale** — the *standardized* sum converges, not the sum itself.
5. **Using delta method with $g'(\mu) = 0$** — the result degenerates; need the second-order version.
6. **Treating large deviations as exact** — they give exponential rates; constants require care.

---

## 9.15 Key Takeaways

- Four modes: distribution, probability, almost sure, $L^p$; a.s. ⇒ prob ⇒ dist; $L^p$ ⇒ prob.
- **WLLN:** $\bar{X}_n \xrightarrow{p} \mu$ (Chebyshev proof).
- **SLLN:** $\bar{X}_n \xrightarrow{a.s.} \mu$ (Borel–Cantelli).
- **CLT:** standardized sums ⇒ $N(0,1)$, whenever variance is finite.
- Lindeberg/Lyapunov: conditions for non-identical independent variables.
- Slutsky: mixed convergence for ratios/linear combos.
- Delta method: normality of functions of asymptotically-normal estimators.
- LIL: exact fluctuation frontier $\sqrt{2n\ln\ln n}$.
- Stable laws extend CLT to infinite variance (Cauchy $\alpha=1$, normal $\alpha=2$).
- EVT governs maxima (Gumbel/Fréchet/Weibull).
- Large deviations: rare-event probabilities decay as $e^{-nI}$.

**Next:** Module 10 — Measure-theoretic foundations, the rigorous language of modern probability.
