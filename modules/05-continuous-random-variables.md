# Module 5: Continuous Random Variables

> **Big Picture:** Height, time, temperature, error, price — these aren't counts; they're continuous. A continuous random variable can take *any* value in an interval. Since there are infinitely many values, the probability of hitting *any single exact value* is 0. Instead, we work with **densities** and **areas**. This module rewires how you think about probability: from summing to integrating.

---

## 5.1 Probability Density Function (PDF)

For a continuous RV $X$, the **PDF** $f(x)$ is a function with:

1. $f(x) \ge 0$ for all $x$.
2. $\int_{-\infty}^{\infty} f(x)\, dx = 1$ (total area = 1).
3. For any interval $[a, b]$:
   $$\boxed{P(a \le X \le b) = \int_a^b f(x)\, dx}$$

**Key mental shift:** the probability is the **area under the curve**, not the curve's height. The height $f(x)$ is *not* a probability — it can even exceed 1 (if the interval is narrow, a tall thin density is fine).

**Single points have zero probability:** $P(X = c) = \int_c^c f(x)\, dx = 0$. So $P(a < X < b) = P(a \le X \le b)$ for continuous RVs. The distinction between $\le$ and $<$ doesn't matter for probability (though it matters for CDF continuity, §5.2).

> **Example (uniform).** $X \sim \text{Unif}(0, 1)$: $f(x) = 1$ for $0 \le x \le 1$, else 0.
> $$P(0.2 \le X \le 0.5) = \int_{0.2}^{0.5} 1 \, dx = 0.3$$
> Area check: a rectangle of width 0.3 and height 1.

> **Example (exponential).** $X \sim \text{Exp}(\lambda)$: $f(x) = \lambda e^{-\lambda x}$ for $x \ge 0$.
> $$P(X \ge t) = \int_t^\infty \lambda e^{-\lambda x} dx = e^{-\lambda t}$$

---

## 5.2 Cumulative Distribution Function (CDF)

Identical definition as for discrete:

$$F(x) = P(X \le x) = \int_{-\infty}^{x} f(t)\, dt$$

**Conversely, the PDF is the derivative of the CDF** (where it's continuous):
$$f(x) = \frac{d}{dx}F(x)$$

**Properties:** non-decreasing, $F(-\infty) = 0$, $F(+\infty) = 1$, right-continuous, and for continuous RVs also left-continuous (no jumps).

> **Example (exponential).** $F(x) = 1 - e^{-\lambda x}$ for $x \ge 0$. Check: $\frac{d}{dx}(1 - e^{-\lambda x}) = \lambda e^{-\lambda x} = f(x)$. ✓

---

## 5.3 Area Under the Density Curve

Every probability question about a continuous RV reduces to "find the area under $f$." Three tools:

1. **Direct integration** when $f$ is a simple function.
2. **CDF lookup** when using standard tables (normal, t, chi-square, F).
3. **Geometry** when the density is piecewise constant (uniform).

**Sanity checks (always use them):**
- $\int_{-\infty}^{\infty} f = 1$.
- All probabilities in $[0,1]$.
- Larger interval ⇒ larger probability.

---

## 5.4 Continuous Expectation

$$\boxed{E[X] = \int_{-\infty}^{\infty} x\, f(x)\, dx}$$

More generally, $E[g(X)] = \int_{-\infty}^{\infty} g(x) f(x)\, dx$.

**All the discrete rules carry over:**
- Linearity: $E[aX + b] = aE[X] + b$, $E[X+Y] = E[X] + E[Y]$ (no independence needed).
- $\operatorname{Var}(X) = E[X^2] - (E[X])^2 = \int x^2 f(x)\, dx - \left(\int x f(x) dx\right)^2$.
- $\sigma_X = \sqrt{\operatorname{Var}(X)}$.

> **Example (uniform).** $X \sim \text{Unif}(0,1)$.
> $$E[X] = \int_0^1 x\, dx = \frac12, \qquad E[X^2] = \int_0^1 x^2 dx = \frac13, \qquad \operatorname{Var}(X) = \frac13 - \frac14 = \frac{1}{12}$$

---

## 5.5 Continuous Variance

$$\operatorname{Var}(X) = \int_{-\infty}^{\infty} (x - E[X])^2 f(x)\, dx = E[X^2] - (E[X])^2$$

**Properties:** $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$; for independent $X, Y$, $\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.

---

## 5.6 Transformations of Random Variables

Given $X$ with density $f_X$ and a function $g$, what is the density of $Y = g(X)$?

**General strategy — use the CDF:**
1. Write $F_Y(y) = P(Y \le y) = P(g(X) \le y)$.
2. Solve for $X$: rewrite as an event on $X$, then integrate $f_X$.
3. Differentiate: $f_Y(y) = F_Y'(y)$.

**The transformation formula (monotone $g$):** if $g$ is strictly increasing (or decreasing) with inverse $h = g^{-1}$, then
$$f_Y(y) = f_X(h(y)) \cdot |h'(y)|$$

> **Example (linear).** $Y = aX + b$, $a > 0$. Then $h(y) = (y-b)/a$, $h'(y) = 1/a$:
> $$f_Y(y) = \frac{1}{|a|} f_X\left(\frac{y-b}{a}\right)$$

> **Example (square).** $X \sim \text{Unif}(0,1)$, $Y = X^2$.
> - CDF: $F_Y(y) = P(X^2 \le y) = P(X \le \sqrt{y}) = \sqrt{y}$ for $0 \le y \le 1$.
> - PDF: $f_Y(y) = \frac{1}{2\sqrt{y}}$, $0 < y \le 1$. Check $\int_0^1 \frac{dx}{2\sqrt{x}} = 1$. ✓

**When $g$ is not monotone**, split the domain into monotone pieces and sum contributions. (E.g., $Y = X^2$ for $X \sim N(0,1)$ — see chi-square in §5.12.)

---

## 5.7 Quantile Function

The **quantile function** is the inverse of the CDF:
$$Q(p) = F^{-1}(p) = \min\{x : F(x) \ge p\}$$

It's the value below which a fraction $p$ of the distribution lies.

> **Example.** For $X \sim \text{Exp}(\lambda)$: $F(x) = 1 - e^{-\lambda x}$. Setting $F(Q) = p$:
> $$Q(p) = -\frac{\ln(1-p)}{\lambda}$$
> The median ($p = 0.5$) is $\frac{\ln 2}{\lambda}$. For $\lambda = 1$: median $\approx 0.693$.

**Why quantiles matter:** they define percentiles, confidence intervals, risk metrics (VaR in finance), and enable *inverse transform sampling* (Module 15).

---

## 5.8 Survival Function

The **survival function** (survivor function) is the probability of exceeding $x$:
$$S(x) = P(X > x) = 1 - F(x)$$

> **Example.** Exponential: $S(x) = e^{-\lambda x}$. Survival decays exponentially — the "half-life" interpretation: after $\frac{\ln 2}{\lambda}$ time, half the population remains.

**Uses:** survival analysis, reliability (Module 16), engineering lifetimes.

---

## 5.9 Hazard Function

The **hazard function** is the instantaneous failure rate at time $t$, given survival to $t$:

$$h(t) = \lim_{\Delta t \to 0} \frac{P(t \le X < t + \Delta t \mid X \ge t)}{\Delta t} = \frac{f(t)}{S(t)}$$

**Relationship:** $f(t) = h(t) S(t)$, and
$$S(t) = \exp\left(-\int_0^t h(s)\, ds\right), \qquad f(t) = h(t) e^{-\int_0^t h(s)\, ds}$$

- Constant hazard ($h = \lambda$) → exponential: "no aging," memoryless.
- Increasing hazard → wear-out (aging components).
- Decreasing hazard → burn-in / infant mortality.

> **Example.** Constant hazard $\lambda$: $S(t) = e^{-\lambda t}$, $f(t) = \lambda e^{-\lambda t}$. ✓ matches Exp($\lambda$).

---

## 5.10 Median and Percentiles

- **$p$-th percentile**: $x_p$ with $F(x_p) = p$.
- **Median** = 50th percentile: half the mass below, half above.
- **IQR** = $x_{0.75} - x_{0.25}$ (interquartile range) — a robust spread measure.

> **Example.** $X \sim \text{Exp}(1)$: median $= \ln 2 \approx 0.693$, while the mean is 1. For skewed distributions, median < mean (right skew).

---

## 5.11 Continuous Distribution Cheat Sheet

### Uniform $\text{Unif}(a, b)$
$$f(x) = \frac{1}{b-a}, \quad a \le x \le b; \qquad F(x) = \frac{x-a}{b-a}$$
$$E[X] = \frac{a+b}{2}, \quad \operatorname{Var}(X) = \frac{(b-a)^2}{12}$$

### Exponential $\text{Exp}(\lambda)$
Models waiting times, lifetimes, decay.
$$f(x) = \lambda e^{-\lambda x}, \quad x \ge 0; \qquad F(x) = 1 - e^{-\lambda x}$$
$$E[X] = \frac{1}{\lambda}, \quad \operatorname{Var}(X) = \frac{1}{\lambda^2}$$

**Memoryless:** $P(X > s + t \mid X > s) = P(X > t)$. The only continuous distribution with this property.

> **Example.** Bus arrival time $\sim \text{Exp}(\frac{1}{10})$ (mean 10 min). $P(\text{wait} > 15) = e^{-1.5} \approx 0.223$.

### Gamma $\text{Gamma}(\alpha, \lambda)$
Generalizes exponential (waiting time for the $\alpha$-th event in a Poisson process).
$$f(x) = \frac{\lambda^\alpha}{\Gamma(\alpha)} x^{\alpha-1} e^{-\lambda x}, \quad x \ge 0$$
$$E[X] = \frac{\alpha}{\lambda}, \quad \operatorname{Var}(X) = \frac{\alpha}{\lambda^2}$$

Here $\Gamma(\alpha) = \int_0^\infty t^{\alpha-1} e^{-t} dt$; $\Gamma(n) = (n-1)!$ for integers.

- $\alpha = 1$ → exponential.
- $\text{Gamma}(\alpha_1, \lambda) + \text{Gamma}(\alpha_2, \lambda) = \text{Gamma}(\alpha_1+\alpha_2, \lambda)$ (independent).

### Beta $\text{Beta}(\alpha, \beta)$
Supported on $[0,1]$ — the natural prior for probabilities (Module 13).
$$f(x) = \frac{x^{\alpha-1}(1-x)^{\beta-1}}{B(\alpha,\beta)}, \quad 0 \le x \le 1, \quad B(\alpha,\beta) = \frac{\Gamma(\alpha)\Gamma(\beta)}{\Gamma(\alpha+\beta)}$$
$$E[X] = \frac{\alpha}{\alpha+\beta}, \quad \operatorname{Var}(X) = \frac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}$$

- $\alpha = \beta = 1$ → uniform on $[0,1]$.
- $\alpha > \beta$ → mass near 1 (high probability), etc.

---

## 5.12 Normal Distribution

$$X \sim N(\mu, \sigma^2): \qquad f(x) = \frac{1}{\sqrt{2\pi}\,\sigma} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$$

- Bell-shaped, symmetric around $\mu$; $\sigma$ controls spread (inflection points at $\mu \pm \sigma$).
- $E[X] = \mu$, $\operatorname{Var}(X) = \sigma^2$.
- **Empirical rule:** ≈68% within $\mu \pm \sigma$, ≈95% within $\mu \pm 2\sigma$, ≈99.7% within $\mu \pm 3\sigma$.

**Moment-generating niceties:** any linear combination of independent normals is normal:
$$X \sim N(\mu_1, \sigma_1^2),\ Y \sim N(\mu_2, \sigma_2^2),\ \text{independent} \Rightarrow aX + bY \sim N(a\mu_1 + b\mu_2,\ a^2\sigma_1^2 + b^2\sigma_2^2)$$

---

## 5.13 Standard Normal

The **standard normal** is $Z \sim N(0,1)$:
$$f(z) = \frac{1}{\sqrt{2\pi}} e^{-z^2/2}, \qquad \Phi(z) = P(Z \le z)$$

**Standardization:** any normal becomes standard via
$$Z = \frac{X - \mu}{\sigma}, \qquad P(X \le x) = \Phi\left(\frac{x - \mu}{\sigma}\right)$$

> **Example.** Heights $X \sim N(170, 25)$ (cm). $P(X \le 180)$?
> $$z = \frac{180 - 170}{5} = 2, \qquad P(X \le 180) = \Phi(2) \approx 0.9772$$

**Symmetric facts:** $\Phi(-z) = 1 - \Phi(z)$; $z_{0.975} = 1.96$ (95% confidence interval multiplier).

---

## 5.14 Lognormal Distribution

If $\ln X \sim N(\mu, \sigma^2)$, then $X$ is **lognormal**.
$$f(x) = \frac{1}{x\sqrt{2\pi}\,\sigma} e^{-\frac{(\ln x - \mu)^2}{2\sigma^2}}, \quad x > 0$$
$$E[X] = e^{\mu + \sigma^2/2}, \quad \operatorname{Var}(X) = e^{2\mu + \sigma^2}(e^{\sigma^2} - 1)$$

**Why it matters:** multiplicative growth (stock prices, incomes, particle sizes) becomes additive on the log scale. The product of many independent factors → lognormal (multiplicative CLT analogue).

> **Example.** Stock price $S_1 = S_0 e^{X}$, $X \sim N(\mu,\sigma^2)$ → $S_1$ lognormal. This is the geometric Brownian motion model (Module 12).

---

## 5.15 Chi-Square Distribution

If $Z_1, \ldots, Z_k$ are i.i.d. standard normal, then
$$X = Z_1^2 + \cdots + Z_k^2 \sim \chi^2_k \qquad (\text{chi-square with } k \text{ degrees of freedom})$$
$$f(x) = \frac{x^{k/2 - 1} e^{-x/2}}{2^{k/2}\Gamma(k/2)}, \quad x \ge 0$$
$$E[X] = k, \quad \operatorname{Var}(X) = 2k$$

**Facts:**
- $\chi^2_1 = Z^2$ — square of a standard normal (this is the "non-monotone transform" example from §5.6).
- Sum of independent $\chi^2_{k_1} + \chi^2_{k_2} = \chi^2_{k_1 + k_2}$.
- Special case of Gamma($k/2, 1/2$).
- **Uses:** goodness-of-fit tests, variance estimation, confidence intervals for $\sigma^2$.

> **Example.** Sample variance: $\frac{(n-1)S^2}{\sigma^2} \sim \chi^2_{n-1}$ under normality.

---

## 5.16 Student's t-Distribution

$$T = \frac{Z}{\sqrt{V/k}} \quad \text{with } Z \sim N(0,1),\ V \sim \chi^2_k,\ \text{independent}$$

$$f(t) = \frac{\Gamma\left(\frac{k+1}{2}\right)}{\sqrt{k\pi}\,\Gamma\left(\frac{k}{2}\right)} \left(1 + \frac{t^2}{k}\right)^{-\frac{k+1}{2}}$$

- Symmetric about 0, heavier tails than normal (more outliers).
- $k \to \infty$: converges to standard normal.
- **Uses:** t-tests and confidence intervals when the population standard deviation is unknown — the workhorse of statistics.

> **Example.** $t$ interval for the mean: $\bar{X} \pm t_{n-1, 0.975} \cdot \frac{S}{\sqrt{n}}$. For small samples you use $t$, not $z$, because the extra uncertainty in estimating $\sigma$ demands wider intervals.

---

## 5.17 F-Distribution

$$F = \frac{V_1 / d_1}{V_2 / d_2}, \quad V_1 \sim \chi^2_{d_1},\ V_2 \sim \chi^2_{d_2},\ \text{independent}$$

- Non-negative, right-skewed.
- **Uses:** comparing two variances, ANOVA, regression model comparisons.

**Note:** $T^2 \sim F_{1, k}$ when $T \sim t_k$. If $X \sim F_{d_1, d_2}$ then $1/X \sim F_{d_2, d_1}$.

---

## 5.18 Cauchy Distribution

$$f(x) = \frac{1}{\pi(1 + x^2)}$$

- **No finite mean or variance!** The integrals diverge. The Cauchy is the classic warning that "fat tails" break the usual toolkit.
- $E[X]$ doesn't exist; the law of large numbers fails for Cauchy samples (sample means never stabilize).
- **Connection:** $X = \tan(\Theta)$ with $\Theta \sim \text{Unif}(-\pi/2, \pi/2)$, or ratio $Z_1/Z_2$ of two standard normals.

> **Cautionary example.** Averaging Cauchy data: 1000 samples and the running average still jumps wildly. Central limit theorem does *not* apply (no finite variance).

---

## 5.19 Pareto Distribution

$$f(x) = \frac{\alpha x_m^\alpha}{x^{\alpha+1}}, \quad x \ge x_m > 0$$
$$E[X] = \frac{\alpha x_m}{\alpha - 1} \ (\text{if } \alpha > 1), \qquad \operatorname{Var}(X) \text{ exists only if } \alpha > 2$$

- Power-law / heavy tail: "80-20 rule" (20% of people hold 80% of wealth).
- **Uses:** income/wealth distributions, city sizes, file sizes, extreme events.
- **Log-log linearity:** $\ln f(x) = \text{const} - (\alpha+1)\ln x$ — a straight line on log-log axes, the signature of power laws.

---

## 5.20 Weibull Distribution

$$f(x) = \frac{k}{\lambda}\left(\frac{x}{\lambda}\right)^{k-1} e^{-(x/\lambda)^k}, \quad x \ge 0$$
$$S(x) = e^{-(x/\lambda)^k}, \qquad h(x) = \frac{k}{\lambda}\left(\frac{x}{\lambda}\right)^{k-1}$$

- Shape $k$: $k < 1$ decreasing hazard (infant mortality), $k = 1$ constant hazard (→ exponential), $k > 1$ increasing hazard (wear-out).
- **Uses:** reliability, component lifetimes, wind speeds.

> **Example.** $k = 2$ (Rayleigh): quadratic hazard — good model for parts that degrade with age.

---

## 5.21 Extreme Value Distributions

Three families (by tail behavior), unified by the **Generalized Extreme Value (GEV)** distribution:

$$F(x) = \exp\left\{-\left(1 + \xi\frac{x - \mu}{\sigma}\right)^{-1/\xi}\right\}$$

- **Gumbel** ($\xi \to 0$): exponential tails. Maxima of light-tailed variables (normal, exponential).
- **Fréchet** ($\xi > 0$): polynomial (heavy) tails. Maxima of heavy-tailed variables (Pareto, t).
- **Weibull** ($\xi < 0$): bounded tails. Maxima of bounded variables (uniform).

**Use case:** "What's the 100-year flood?" — model the *maximum* of many observations, not the average. Extreme value theory (Module 16) formalizes this.

> **Example (Gumbel).** $F(x) = e^{-e^{-(x-\mu)/\beta}}$, mode at $x = \mu$. Used for record temperatures, insurance catastrophes, network delays.

---

## 5.22 Transformations Summary Table

| Transform | Distribution | Result |
|---|---|---|
| $Z = (X-\mu)/\sigma$, $X \sim N(\mu,\sigma^2)$ | Normal | $N(0,1)$ |
| $Z^2$, $Z \sim N(0,1)$ | Normal | $\chi^2_1$ |
| Sum of $k$ squared normals | Normal | $\chi^2_k$ |
| $\frac{Z}{\sqrt{V/k}}$, $Z \sim N(0,1)$, $V \sim \chi^2_k$ | Normal/Chi-sq | $t_k$ |
| Ratio of independent chi-squares / df | Chi-square | $F_{d_1,d_2}$ |
| $e^X$, $X \sim N(\mu,\sigma^2)$ | Normal | Lognormal |
| $Z_1/Z_2$ (standard normals) | Normal | Cauchy |
| $X = -\frac{1}{\lambda}\ln U$, $U \sim \text{Unif}(0,1)$ | Uniform | $\text{Exp}(\lambda)$ |

---

## 5.23 Worked Problems

**Problem 1.** $X \sim \text{Unif}(0, 10)$. Find $P(2 < X < 5)$ and the CDF.
- $P = \frac{5-2}{10} = 0.3$. $F(x) = x/10$ on $[0,10]$.

**Problem 2.** $X \sim \text{Exp}(\lambda = 0.5)$. Find the median and $P(X \le 4)$.
- $P(X\le 4) = 1 - e^{-0.5 \cdot 4} = 1 - e^{-2} \approx 0.865$.
- Median $= \frac{\ln 2}{0.5} = 1.386$.

**Problem 3.** $X \sim N(100, 15)$. Find $P(85 \le X \le 115)$.
- $z = \pm 1$, so $P = \Phi(1) - \Phi(-1) \approx 0.6826$. ✓ empirical rule.

**Problem 4.** $X$ has density $f(x) = cx^2$ on $[0,1]$, 0 elsewhere. Find $c$, $E[X]$, $\operatorname{Var}(X)$.
- $\int_0^1 cx^2 dx = \frac c3 = 1 \Rightarrow c = 3$.
- $E[X] = \int_0^1 3x^3 dx = \frac34$.
- $E[X^2] = \int_0^1 3x^4 dx = \frac35$, so $\operatorname{Var}(X) = \frac35 - \frac{9}{16} = \frac{3}{80}$.

**Problem 5.** $Y = 3X + 2$ with $X \sim \text{Unif}(0,1)$. Find $f_Y$.
- $f_X(x) = 1$. $y = 3x+2$, $x = (y-2)/3$, $dx/dy = 1/3$.
- $f_Y(y) = 1 \cdot \frac13 = \frac13$ for $2 \le y \le 5$. ✓ (uniform on length-3 interval)

---

## 5.24 Common Beginner Mistakes

1. **Thinking $f(x)$ is a probability** — it's a density; only areas give probabilities.
2. **Forgetting $\int_{-\infty}^\infty f = 1$** — always check normalization ($c$ problems).
3. **Using $\le$ vs $<$ incorrectly** — irrelevant for continuous RVs (probability 0 at points).
4. **Applying normal table to non-standard normal** — standardize first!
5. **Assuming everything has a mean/variance** — Cauchy, Pareto ($\alpha \le 2$) don't.
6. **Confusing $P(X \le x)$ with $P(X \ge x)$** — that's the survival function.

---

## 5.25 Key Takeaways

- Continuous RV: probability = area under the PDF; single points have probability 0.
- $F(x) = \int_{-\infty}^x f(t)dt$; $f = F'$; quantile function = inverse CDF.
- $E[X] = \int x f(x) dx$; variance by $E[X^2] - (E[X])^2$.
- Transformations: CDF method first, then differentiate (with $|h'|$ for monotone maps).
- Survival $S = 1 - F$; hazard $h = f/S$; exponential has constant hazard.
- Master: Uniform, Exponential, Gamma, Beta, Normal, Standard Normal, Lognormal, Chi-square, t, F, Cauchy, Pareto, Weibull, Extreme value.

**Next:** Module 6 — Joint distributions, dependence, and multiple random variables.
