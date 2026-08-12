# Module 4: Random Variables and Discrete Distributions

> **Big Picture:** Until now we worked with events ("the die shows even"). Real problems need *numbers* ("how many times does 6 come up in 10 rolls?", "how much money do I expect to win?"). A **random variable** turns outcomes into numbers, and a **distribution** tells you which numbers are likely. This is the heart of elementary probability.

---

## 4.1 Random Variables

A **random variable** (RV), usually written $X$, $Y$, $Z$, is a function that assigns a real number to each outcome of a random experiment.

$$X : \Omega \to \mathbb{R}$$

> **Example.** Flip two coins. Outcomes $\{HH, HT, TH, TT\}$. Let $X$ = number of heads. Then:
> - $X(HH) = 2$, $X(HT) = 1$, $X(TH) = 1$, $X(TT) = 0$.

**Why call it "random"?** The value isn't known until the experiment runs. After the experiment, $X$ takes a *definite* value; before, $X$ is a "random number" whose behavior is described by its distribution.

**Types:**
- **Discrete RV:** takes a countable set of values (e.g., counts). Examples: number of heads, number of customers, number of defects.
- **Continuous RV:** takes any value in an interval (Module 5). Examples: height, time, temperature.

> **Notation convention:** capital $X$ = the random variable; lowercase $x$ = a specific value it might take. $P(X = x)$ = probability that the RV equals that specific value.

---

## 4.2 Discrete Random Variables and the Probability Mass Function

A **probability mass function (PMF)**, written $p(x) = P(X = x)$, gives the probability of each possible value of a discrete RV.

**Properties:**
1. $p(x) \ge 0$ for all $x$.
2. $\sum_{\text{all } x} p(x) = 1$ (the probabilities over all values must sum to 1).
3. For any event $A$: $P(X \in A) = \sum_{x \in A} p(x)$.

> **Example.** $X$ = number of heads in 2 flips.
> $$p(0) = \frac14, \quad p(1) = \frac12, \quad p(2) = \frac14$$
> Check: $\frac14 + \frac12 + \frac14 = 1$. ✓
>
> $P(X \ge 1) = p(1) + p(2) = \frac34$.

---

## 4.3 Cumulative Distribution Function

The **CDF** is defined for *any* RV (discrete or continuous):

$$F(x) = P(X \le x)$$

**Properties:**
- $F$ is non-decreasing.
- $\lim_{x\to -\infty} F(x) = 0$, $\lim_{x \to +\infty} F(x) = 1$.
- $F$ is right-continuous.
- $P(a < X \le b) = F(b) - F(a)$.

> **Example.** For $X$ = heads in 2 flips:
> $$F(x) = \begin{cases} 0 & x < 0 \\ \frac14 & 0 \le x < 1 \\ \frac34 & 1 \le x < 2 \\ 1 & x \ge 2 \end{cases}$$

For discrete RVs, the CDF is a "staircase"; jumps happen at the values with positive PMF, and the jump size equals the PMF value.

---

## 4.4 Support of a Random Variable

The **support** of $X$ is the set of values where the PMF (or PDF) is positive — the values that can actually occur.

> **Examples:**
> - Heads in 2 flips: support $\{0, 1, 2\}$.
> - Poisson: support $\{0, 1, 2, \ldots\}$ (all non-negative integers).
> - Uniform on $[a,b]$: support $[a,b]$.

---

## 4.5 Expectation (Expected Value, Mean)

The **expectation** $E[X]$ is the "long-run average" — if you repeat the experiment many times, the average of the observed values settles near $E[X]$.

$$\boxed{E[X] = \sum_x x\, p(x)}$$

Weight each value by its probability.

> **Example.** Fair die: $E[X] = \sum_{i=1}^6 i \cdot \frac16 = \frac{21}{6} = 3.5$.

**For any function $g$:**
$$E[g(X)] = \sum_x g(x)\, p(x)$$

**Linearity (huge):** for any constants $a, b$ and any RVs $X, Y$,
$$\boxed{E[aX + b] = aE[X] + b} \qquad \boxed{E[X + Y] = E[X] + E[Y]}$$
Linearity holds even when $X$ and $Y$ are **dependent**. No independence required. This single fact powers dozens of problems.

> **Example.** 100 coin flips, $X$ = number of heads. $E[X] = \sum_{i=1}^{100} E[I_i] = 100 \times \frac12 = 50$, using indicator variables (below).

---

## 4.6 Variance and Standard Deviation

The **variance** measures how spread out the distribution is around the mean — the average squared deviation:

$$\boxed{\operatorname{Var}(X) = E[(X - E[X])^2] = E[X^2] - (E[X])^2}$$

The **standard deviation** is $\sigma_X = \sqrt{\operatorname{Var}(X)}$ — the "typical" distance from the mean, in the same units as $X$.

> **Example.** Fair die. $E[X] = 3.5$.
> $$E[X^2] = \sum_{i=1}^6 i^2 \cdot \frac16 = \frac{91}{6} \approx 15.17$$
> $$\operatorname{Var}(X) = \frac{91}{6} - (3.5)^2 = 15.17 - 12.25 = 2.9167, \qquad \sigma \approx 1.708$$

**Properties:**
- $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ (adding a constant doesn't change spread; scaling multiplies the spread).
- If $X$ and $Y$ are *independent*: $\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.
- If dependent, there's a covariance correction (Module 6).

---

## 4.7 Moments

The **$k$-th raw moment** is $E[X^k]$. The **$k$-th central moment** is $E[(X - E[X])^k]$.

- $E[X]$ = first raw moment = mean.
- $E[X^2]$ = second raw moment; $\operatorname{Var}(X) = E[X^2] - (E[X])^2$.
- Third central moment → **skewness** (asymmetry): positive = long right tail.
- Fourth central moment → **kurtosis** (tail heaviness / peakedness).

Standardized versions:
- Skewness: $\text{Skew}(X) = E[((X-\mu)/\sigma)^3]$.
- Excess kurtosis: $\text{Kurt}(X) = E[((X-\mu)/\sigma)^4] - 3$.

> **Why care?** Finance uses skew and kurtosis to model returns; ML uses moments for diagnostics. Moments also connect to generating functions (Module 8).

---

## 4.8 Quantiles, Median, and Mode

- **Quantile $q_p$** (or $p$-th percentile): the smallest $x$ with $F(x) \ge p$. The 0.5 quantile is the median.
- **Median:** a value with $P(X \le \text{med}) \ge 0.5$ and $P(X \ge \text{med}) \ge 0.5$. Half the mass below, half above.
- **Mode:** a value that maximizes the PMF (or PDF) — the most likely value.

> **Example.** PMF $p(0)=0.1$, $p(1)=0.3$, $p(2)=0.4$, $p(3)=0.2$.
> - Mean $= 0(0.1)+1(0.3)+2(0.4)+3(0.2) = 1.7$.
> - Mode $= 2$ (highest probability).
> - Median: smallest $x$ with $F(x)\ge 0.5$. $F(1) = 0.4 < 0.5$, $F(2) = 0.8 \ge 0.5$ → median $= 2$.

---

## 4.9 Indicator Random Variables

The **indicator** of an event $A$ is $I_A = 1$ if $A$ happens, $0$ otherwise.

**Golden facts:**
- $E[I_A] = P(A)$.
- $\operatorname{Var}(I_A) = P(A)(1 - P(A))$.
- Counting = sum of indicators: $N = \sum I_{A_i}$ counts how many of the events occurred.

> **Example.** $X$ = number of heads in $n$ flips $= \sum_{i=1}^n I_i$ where $I_i$ = "flip $i$ is heads". Then
> $$E[X] = n \cdot \frac12 = \frac n2$$
> by linearity, with zero effort. This is the standard trick for the coupon collector problem (Module 2) and much more.

---

## 4.10 Linearity of Expectation — The Secret Weapon

$$E\left[\sum_{i=1}^{n} X_i\right] = \sum_{i=1}^{n} E[X_i] \qquad \text{regardless of dependence}$$

This is *always true* (given finite means). No independence assumption needed.

> **Example (random permutation).** $n$ people get hats back randomly. $X$ = number who get their own hat. Let $I_i$ = "person $i$ gets own hat". Then $P(I_i = 1) = \frac{1}{n}$, so $E[X] = n \cdot \frac1n = 1$. *On average exactly one person gets their own hat back, no matter how big $n$ is.* The distribution (Module 2 matching problem) is approximately Poisson(1).

---

## 4.11 Discrete Distribution Cheat Sheet

### Bernoulli $X \sim \text{Bernoulli}(p)$
Single trial, success probability $p$.
$$P(X=1) = p, \quad P(X=0) = 1-p$$
$$E[X] = p, \quad \operatorname{Var}(X) = p(1-p)$$

### Binomial $X \sim \text{Binomial}(n, p)$
Number of successes in $n$ independent Bernoulli($p$) trials.
$$P(X=k) = \binom{n}{k} p^k (1-p)^{n-k}, \quad k = 0, \ldots, n$$
$$E[X] = np, \quad \operatorname{Var}(X) = np(1-p)$$

> **Example.** 10 free throws, each 70%: $P(\text{exactly 8}) = \binom{10}{8}(0.7)^8(0.3)^2 \approx 0.2335$.

**Binomial = sum of i.i.d. Bernoullis.** If $X_i \sim \text{Bernoulli}(p)$ independent, $X = \sum X_i \sim \text{Binomial}(n,p)$.

### Geometric $X \sim \text{Geometric}(p)$
Number of *trials until the first success* (support $\{1,2,\ldots\}$).
$$P(X=k) = (1-p)^{k-1} p$$
$$E[X] = \frac{1}{p}, \quad \operatorname{Var}(X) = \frac{1-p}{p^2}$$

**Memoryless property:** $P(X > n+m \mid X > n) = P(X > m)$. The process "forgets" the past — like a new coin that always restarts.

> **Example.** Roll a die until you get a 6. Expected rolls $= \frac{1}{1/6} = 6$.

*(Note: some books define Geometric as the number of *failures before* the first success, support $\{0,1,\ldots\}$ — always check the book's convention.)*

### Negative Binomial $X \sim \text{NB}(r, p)$
Number of trials until the $r$-th success.
$$P(X=k) = \binom{k-1}{r-1} p^r (1-p)^{k-r}, \quad k \ge r$$
$$E[X] = \frac{r}{p}, \quad \operatorname{Var}(X) = \frac{r(1-p)}{p^2}$$

> **Example.** Rolls of a die until the 3rd 6: expected $\frac{3}{1/6} = 18$ rolls.

### Hypergeometric
$N$ items, $K$ "success" items. Draw $n$ **without replacement**. Number of successes $X$:
$$P(X=k) = \frac{\binom{K}{k}\binom{N-K}{n-k}}{\binom{N}{n}}$$
$$E[X] = n\frac{K}{N}$$
Note: unlike binomial, draws are *not* independent, and $X$ is bounded by $\min(K, n)$.

> **Example.** 10 light bulbs, 3 defective. Draw 4. $P(\text{exactly 1 defective}) = \frac{\binom{3}{1}\binom{7}{3}}{\binom{10}{4}} = \frac{105}{210} = \frac12$.

### Poisson $X \sim \text{Poisson}(\lambda)$
Counts of rare events in a fixed interval: support $\{0,1,2,\ldots\}$.
$$P(X=k) = \frac{e^{-\lambda}\lambda^k}{k!}$$
$$E[X] = \lambda, \quad \operatorname{Var}(X) = \lambda$$

Mean = variance is the signature of Poisson.

> **Example.** A store averages 5 customers/hour. $P(\text{exactly 3 in an hour}) = \frac{e^{-5}5^3}{3!} \approx 0.140$.

---

## 4.12 Poisson Approximation to the Binomial

When $n$ is large and $p$ is small (with $np = \lambda$ moderate, rule of thumb: $n \ge 100$, $p \le 0.05$):

$$\text{Binomial}(n, p) \approx \text{Poisson}(np)$$

$$P(X=k) = \binom{n}{k}p^k(1-p)^{n-k} \approx \frac{e^{-np}(np)^k}{k!}$$

> **Example.** 1000 people, each has a 0.002 chance of a rare side effect. Number affected $X$.
> - Exact: $P(X = 3) = \binom{1000}{3}(0.002)^3(0.998)^{997} \approx 0.1804$.
> - Poisson($\lambda = 2$): $P(X=3) = \frac{e^{-2} 2^3}{3!} \approx 0.1804$. ✓
>
> Reason it works: rare successes are "approximately independent" when spread over many trials.

---

## 4.13 Multinomial Distribution

The $k$-outcome generalization of binomial. $n$ independent trials, outcome $i$ has probability $p_i$ (with $\sum p_i = 1$). Counts $X_1, \ldots, X_k$ (with $\sum X_i = n$):

$$P(X_1 = n_1, \ldots, X_k = n_k) = \frac{n!}{n_1! \cdots n_k!}\, p_1^{n_1} \cdots p_k^{n_k}$$

Each marginal $X_i \sim \text{Binomial}(n, p_i)$, with $E[X_i] = np_i$.

> **Example.** Rolling a die 10 times: $P(\text{3 ones, 2 twos, 5 others}) = \frac{10!}{3!\,2!\,5!}\left(\frac16\right)^3\left(\frac16\right)^2\left(\frac23\right)^5$.

---

## 4.14 Discrete Uniform Distribution

All $n$ values equally likely: $X \sim \text{Unif}\{a, a+1, \ldots, b\}$, $n = b-a+1$.
$$P(X = k) = \frac{1}{n}, \quad E[X] = \frac{a+b}{2}, \quad \operatorname{Var}(X) = \frac{n^2 - 1}{12}$$

> **Example.** A fair die: $E = 3.5$, $\operatorname{Var} = \frac{36-1}{12} = \frac{35}{12} \approx 2.92$. ✓ (matches §4.6)

---

## 4.15 Zipf Distribution

$$P(X = k) = \frac{1/k^s}{\sum_{j=1}^{N} 1/j^s}, \quad k = 1, \ldots, N$$

A heavy-tailed power law: small values are extremely common, large values rare but with long tail. With $s=1$ it's the classic Zipf law.

> **Example.** Word frequencies in natural language follow approximately Zipf: the most common word appears about twice as often as the second, three times as often as the third, etc. Same pattern in city populations, web page popularity.

---

## 4.16 Benford's Law

**Benford's law:** in many real-world datasets, the first significant digit $D$ is not uniform:

$$P(D = d) = \log_{10}\left(1 + \frac{1}{d}\right), \quad d = 1, \ldots, 9$$

| $d$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| $P$ | 0.301 | 0.176 | 0.125 | 0.097 | 0.079 | 0.067 | 0.058 | 0.051 | 0.046 |

> **Uses:** fraud detection in accounting (fake numbers don't follow Benford), audit of data integrity.
>
> **Why?** Quantities spanning multiple orders of magnitude spend equal *log-time* in each order. The relative spacing of numbers (1 vs 9) makes small leading digits more likely.
>
> **Caveat:** works only for naturally spanning datasets, not for constrained ranges like heights (130–200 cm).

---

## 4.17 Worked Problems

**Problem 1.** $X \sim \text{Binomial}(20, 0.4)$. Find $E[X]$, $\operatorname{Var}(X)$, $P(X = 7)$.
- $E[X] = 20(0.4) = 8$, $\operatorname{Var}(X) = 20(0.4)(0.6) = 4.8$.
- $P(X=7) = \binom{20}{7}(0.4)^7(0.6)^{13} \approx 0.1659$.

**Problem 2.** A fair die is rolled until a 6 appears. Expected number of rolls, and $P(\text{first 6 on roll 4})$?
- $E = 6$; $P(X=4) = (5/6)^3 (1/6) = \frac{125}{1296} \approx 0.096$.

**Problem 3.** The number of emails/hour is Poisson(12). $P(\text{more than 14 in an hour})$?
- $P(X > 14) = 1 - \sum_{k=0}^{14} \frac{e^{-12}12^k}{k!} \approx 0.228$.

**Problem 4.** 5 distinct gifts to 3 kids randomly (each gift to a random kid). $X$ = number of gifts the first kid gets.
- Each gift lands with kid 1 with prob $\frac13$; independent → $X \sim \text{Binomial}(5, \frac13)$.
- $E[X] = 5/3$, $P(X=0) = (2/3)^5$.

**Problem 5.** Show $\operatorname{Var}(X) = E[X^2] - (E[X])^2$.
- $\operatorname{Var}(X) = E[(X - \mu)^2] = E[X^2 - 2\mu X + \mu^2] = E[X^2] - 2\mu E[X] + \mu^2 = E[X^2] - 2\mu^2 + \mu^2 = E[X^2] - \mu^2$. ✓

---

## 4.18 Key Takeaways

- Random variables map outcomes → numbers; $p(x)$ PMF summarizes discrete probabilities.
- CDF $F(x) = P(X \le x)$ works for every RV.
- $E[X] = \sum x p(x)$; $\operatorname{Var}(X) = E[X^2] - (E[X])^2$; $\sigma = \sqrt{\operatorname{Var}}$.
- **Linearity of expectation holds without independence** — use indicators to count.
- Master the canonical distributions: Bernoulli, Binomial, Geometric, Negative Binomial, Hypergeometric, Poisson, Multinomial, Discrete Uniform, Zipf, Benford.
- Poisson ≈ Binomial when $n$ large, $p$ small, $\lambda = np$ moderate.

**Next:** Module 5 — Continuous random variables and their densities.
