# Module 6: Joint Distributions and Dependence

> **Big Picture:** Real life rarely involves one random variable. "What's the joint behavior of height and weight?" "How does two stocks' co-movement work?" This module extends everything to **pairs (and tuples) of random variables**: joint, marginal, and conditional distributions, plus the two quantities that measure dependence — **covariance** and **correlation**. It's the mathematical backbone of statistics, machine learning, and finance.

---

## 6.1 Joint Probability Mass Functions (Discrete)

For discrete $X, Y$, the **joint PMF** is
$$p(x, y) = P(X = x, Y = y)$$

**Properties:**
1. $p(x,y) \ge 0$.
2. $\sum_x \sum_y p(x, y) = 1$.

A **table** is the standard picture:

| $X \backslash Y$ | 0 | 1 | 2 | Row sums $p_X(x)$ |
|---|---|---|---|---|
| 0 | 0.1 | 0.05 | 0.05 | **0.2** |
| 1 | 0.1 | 0.2 | 0.1 | **0.4** |
| 2 | 0.05 | 0.1 | 0.25 | **0.4** |
| Col sums $p_Y(y)$ | **0.25** | **0.35** | **0.4** | 1 |

> **Example questions on this table:**
> - $P(X=1, Y=2) = 0.1$.
> - $P(X \le 1) = 0.2 + 0.4 = 0.6$.
> - $P(X \le 1, Y \ge 1) = 0.05 + 0.05 + 0.2 + 0.1 = 0.4$.

---

## 6.2 Joint Probability Density Functions (Continuous)

For continuous $X, Y$, the **joint PDF** $f(x,y)$ satisfies:
1. $f(x,y) \ge 0$.
2. $\int_{-\infty}^\infty \int_{-\infty}^\infty f(x,y)\, dx\, dy = 1$.
3. For a region $A$: $P((X,Y) \in A) = \iint_A f(x,y)\, dx\, dy$.

Probability = volume under the surface over region $A$.

> **Example.** $f(x,y) = cxy$ for $0 \le x \le 1$, $0 \le y \le 1$; 0 otherwise.
>
> - Normalize: $1 = c \int_0^1 \int_0^1 xy \, dx\, dy = c \left(\frac12\right)\left(\frac12\right) = \frac c4 \Rightarrow c = 4$.
> - $P(X \le 0.5, Y \le 0.5) = 4 \int_0^{0.5}\int_0^{0.5} xy\, dx\, dy = 4\left(\frac{0.25}{2}\right)\left(\frac{0.25}{2}\right) = 0.0625$.

---

## 6.3 Marginal Distributions

Sum (discrete) or integrate (continuous) out the other variable:

$$p_X(x) = \sum_y p(x, y), \qquad f_X(x) = \int_{-\infty}^{\infty} f(x, y)\, dy$$

The marginal is just the original one-variable distribution of $X$, ignoring $Y$.

> **Example (from table above):** $p_X(0) = 0.1 + 0.05 + 0.05 = 0.2$. ✓

> **Example (continuous).** $f(x,y) = 4xy$ on the unit square:
> $$f_X(x) = \int_0^1 4xy\, dy = 4x \cdot \frac12 = 2x, \quad 0 \le x \le 1$$
> Check: $\int_0^1 2x\, dx = 1$. ✓ (So $X \sim \text{Beta}(2,1)$.)

---

## 6.4 Conditional Distributions

Condition on the value of the other variable:

$$p_{X \mid Y}(x \mid y) = \frac{p(x, y)}{p_Y(y)} \qquad \text{(discrete)}$$
$$f_{X \mid Y}(x \mid y) = \frac{f(x, y)}{f_Y(y)} \qquad \text{(continuous, for } y \text{ with } f_Y(y) > 0)$$

For fixed $y$, this is a valid distribution in $x$ (it integrates/sums to 1).

**Conditional expectation:** $E[X \mid Y = y] = \sum_x x\, p_{X\mid Y}(x \mid y)$ or $\int x\, f_{X\mid Y}(x \mid y) dx$. This is a function of $y$.

> **Example (from table).** $p_{X \mid Y}(X = 2 \mid Y = 2) = \frac{p(2,2)}{p_Y(2)} = \frac{0.25}{0.4} = 0.625$.

> **Example (continuous).** $f(x,y) = 4xy$, unit square.
> $$f_{X\mid Y}(x \mid y) = \frac{4xy}{2y} = 2x, \quad 0 \le x \le 1$$
> Notice: doesn't depend on $y$ — a sign of independence (next section).

---

## 6.5 Independence of Random Variables

$X$ and $Y$ are **independent** iff the joint factors into the product of marginals:

$$p(x, y) = p_X(x)\, p_Y(y) \ \forall x,y \qquad \text{or} \qquad f(x,y) = f_X(x)\, f_Y(y) \ \forall x,y$$

**Equivalent conditions:**
- $P(X \le x, Y \le y) = F_X(x) F_Y(y)$ for all $x,y$ (joint CDF = product).
- $f_{X \mid Y}(x \mid y) = f_X(x)$ for all $y$ — conditioning gives no information.
- $E[g(X)h(Y)] = E[g(X)]\,E[h(Y)]$ for all bounded functions $g, h$.

> **Example.** $f(x,y) = 4xy = (2x)(2y)$ on the unit square factors as $f_X(x)f_Y(y)$ — independent. ✓

> **Non-example.** $f(x,y) = x + y$ on the unit square. Cannot factor into $f_X(x) f_Y(y)$ — dependent. (E.g., $P(X \le 0.5, Y \le 0.5)$ differs from the product of marginals.)

---

## 6.6 Covariance

**Covariance** measures the direction of linear dependence:

$$\operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])] = E[XY] - E[X]E[Y]$$

**Interpretation:**
- $\operatorname{Cov} > 0$: when $X$ is above its mean, $Y$ tends to be too (positive co-movement).
- $\operatorname{Cov} < 0$: opposite movement.
- $\operatorname{Cov} = 0$: no *linear* relationship.

**Properties:**
- $\operatorname{Cov}(X, X) = \operatorname{Var}(X)$.
- $\operatorname{Cov}(X, Y) = \operatorname{Cov}(Y, X)$.
- $\operatorname{Cov}(aX + b, cY + d) = ac\,\operatorname{Cov}(X, Y)$.
- $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$.
- **Independent ⇒ Cov = 0** (converse is false!).

> **Trap — zero covariance does NOT mean independent.** Let $X$ be uniform on $\{-1, 0, 1\}$ and $Y = X^2$. Then $E[XY] = E[X^3] = 0 = E[X]E[Y]$, so $\operatorname{Cov} = 0$, yet $Y$ is completely determined by $X$. Dependence, no linear signal.

---

## 6.7 Correlation

**Correlation** normalizes covariance to $[-1, 1]$ (Pearson's correlation coefficient):

$$\rho = \operatorname{Corr}(X, Y) = \frac{\operatorname{Cov}(X, Y)}{\sigma_X \sigma_Y}$$

- $\rho = 1$: perfect positive linear relation ($Y = a + bX$, $b > 0$).
- $\rho = -1$: perfect negative linear relation.
- $\rho = 0$: no linear relation.

**Cauchy–Schwarz gives $|\rho| \le 1$** (Module 7). Correlation is unitless — that's why it beats covariance for comparisons across scales.

> **Example.** Heights $X$ (cm) and weights $Y$ (kg): $\operatorname{Cov}$ could be, say, 62 (kg·cm — hard to interpret), while $\rho \approx 0.65$ — a clear, comparable strength.

---

## 6.8 Covariance Matrix

For a random vector $X = (X_1, \ldots, X_n)$, the **covariance matrix** is the symmetric $n \times n$ matrix:

$$\Sigma_{ij} = \operatorname{Cov}(X_i, X_j), \qquad \Sigma_{ii} = \operatorname{Var}(X_i)$$

**Properties:**
- Symmetric, positive semi-definite.
- Diagonal = variances; off-diagonal = pairwise covariances.
- For any linear map $Y = AX + b$: $\Sigma_Y = A \Sigma_X A^T$.

**Uses:** multivariate normal (§6.13), PCA, Markowitz portfolio theory (variance of portfolio $w^T X$ is $w^T\Sigma w$), Gaussian processes (Module 12).

> **Example.** Two assets, $\sigma_1 = 0.2$, $\sigma_2 = 0.3$, $\rho = 0.5$.
> $$\Sigma = \begin{pmatrix} 0.04 & 0.03 \\ 0.03 & 0.09 \end{pmatrix}$$
> Portfolio $50/50$: variance $= (0.5, 0.5)\Sigma(0.5, 0.5)^T = 0.25(0.04) + 0.25(0.09) + 2(0.5)(0.5)(0.03) = 0.0475$.

---

## 6.9 Sums of Random Variables

**Mean:** always $E[X + Y] = E[X] + E[Y]$ (linearity, no assumptions).

**Variance:** needs the covariance:
$$\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$$
If independent: $\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$.

For $n$ variables: $\operatorname{Var}\left(\sum X_i\right) = \sum \operatorname{Var}(X_i) + 2\sum_{i<j}\operatorname{Cov}(X_i, X_j)$.

> **Example.** Sum of $n$ i.i.d. Bernoulli($p$): $\operatorname{Var}(S_n) = np(1-p)$. ✓ matches Binomial.

**Distribution of sums:**
- Normal + Normal (independent) = Normal (Module 5).
- Poisson + Poisson (independent) = Poisson.
- Gamma + Gamma (same rate) = Gamma.
- Bernoulli+Bernoulli (independent, same p) = Binomial.
- General case: **convolution** (§6.10).

---

## 6.10 Convolution

The distribution of $Z = X + Y$ for independent $X, Y$:

**Discrete:**
$$P(Z = z) = \sum_x P(X = x)\, P(Y = z - x) = (p_X * p_Y)(z)$$

**Continuous:**
$$f_Z(z) = \int_{-\infty}^{\infty} f_X(x)\, f_Y(z - x)\, dx$$

"Flip and slide": convolution measures the total mass of pairs summing to $z$.

> **Example (discrete).** $X, Y$ independent, each uniform on $\{0,1,2\}$.
> $$P(Z = 2) = p(0)p(2) + p(1)p(1) + p(2)p(0) = \frac13 \cdot \frac13 + \frac13 \cdot \frac13 + \frac13 \cdot \frac13 = \frac13$$

> **Example (continuous).** $X, Y \sim \text{Unif}(0,1)$ independent. Sum $Z$ has the triangular density:
> $$f_Z(z) = \begin{cases} z & 0 \le z \le 1 \\ 2 - z & 1 \le z \le 2 \\ 0 & \text{otherwise} \end{cases}$$
> *This is the mother of all "sum of uniforms" results and appears constantly in simulations and CLT demos.*

**MGF trick (Module 8):** convolution in density-land = multiplication in MGF-land: $M_{X+Y}(t) = M_X(t) M_Y(t)$ for independent $X, Y$. Much easier.

---

## 6.11 Order Statistics

Given i.i.d. samples $X_1, \ldots, X_n$, the **order statistics** are the sorted values $X_{(1)} \le X_{(2)} \le \cdots \le X_{(n)}$.

- $X_{(1)}$ = minimum, $X_{(n)}$ = maximum.
- $X_{(k)}$ = $k$-th smallest.

**CDF of the maximum:**
$$F_{X_{(n)}}(x) = P(\text{all} \le x) = F(x)^n$$
**CDF of the minimum:**
$$F_{X_{(1)}}(x) = 1 - (1 - F(x))^n$$

**General $k$-th order statistic density:**
$$f_{X_{(k)}}(x) = \frac{n!}{(k-1)!(n-k)!} F(x)^{k-1} (1 - F(x))^{n-k} f(x)$$

> **Example (uniform).** $X_1, \ldots, X_n \sim \text{Unif}(0,1)$ i.i.d.
> $$E[X_{(1)}] = \frac{1}{n+1}, \qquad E[X_{(n)}] = \frac{n}{n+1}, \qquad E[X_{(k)}] = \frac{k}{n+1}$$

> **Example.** Time to first of $n$ independent Exp($\lambda$) arrivals: $X_{(1)} \sim \text{Exp}(n\lambda)$. Doubling the servers halves the expected first-event time.

---

## 6.12 Minimum and Maximum

- **Max:** $\max(X, Y) \le x \iff X \le x$ and $Y \le x$ → CDF product.
- **Min:** $\min(X, Y) > x \iff X > x$ and $Y > x$ → survival product: $S_{\min}(x) = S_X(x) S_Y(x)$.

> **Example (exponential race).** Two machines with failure rates $\lambda_1, \lambda_2$ (independent).
> - Time until *either* fails: $\text{Exp}(\lambda_1 + \lambda_2)$.
> - Probability machine 1 fails first: $\frac{\lambda_1}{\lambda_1 + \lambda_2}$.
>
> These two facts drive queueing theory (Module 12): an M/M/1 queue's next event is whichever of arrival/service happens first.

---

## 6.13 Bivariate Normal Distribution

$(X, Y) \sim N(\mu_X, \mu_Y, \sigma_X^2, \sigma_Y^2, \rho)$ has joint density:

$$f(x, y) = \frac{1}{2\pi\sigma_X\sigma_Y\sqrt{1-\rho^2}} \exp\left\{-\frac{1}{2(1-\rho^2)}\left[\left(\frac{x-\mu_X}{\sigma_X}\right)^2 - 2\rho\left(\frac{x-\mu_X}{\sigma_X}\right)\left(\frac{y-\mu_Y}{\sigma_Y}\right) + \left(\frac{y-\mu_Y}{\sigma_Y}\right)^2\right]\right\}$$

**Key facts:**
- Marginals are normal: $X \sim N(\mu_X, \sigma_X^2)$, $Y \sim N(\mu_Y, \sigma_Y^2)$.
- Conditional distributions are normal:
  $$X \mid Y = y \sim N\left(\mu_X + \rho \frac{\sigma_X}{\sigma_Y}(y - \mu_Y),\; \sigma_X^2(1-\rho^2)\right)$$
  The conditional mean is *linear in $y$* — the basis of regression!
- **For bivariate normal, $\rho = 0 \iff$ independent.** (Special to the normal family — a rare case where uncorrelated = independent.)
- Density contours are ellipses.

> **Example.** Test scores: $X \sim N(70, 100)$, $Y \sim N(65, 81)$, $\rho = 0.7$.
> - $E[X \mid Y = 70] = 70 + 0.7 \cdot \frac{10}{9}(70 - 65) = 70 + 3.89 = 73.89$.
> - $\operatorname{Var}(X \mid Y = 70) = 100(1 - 0.49) = 51$.

---

## 6.14 Multivariate Normal Distribution

For a random vector $X \sim N(\mu, \Sigma)$:
$$f(x) = \frac{1}{(2\pi)^{n/2}|\Sigma|^{1/2}} \exp\left\{-\frac12 (x - \mu)^T \Sigma^{-1} (x - \mu)\right\}$$

**Key facts:**
- Linear transforms stay normal: $AX + b \sim N(A\mu + b, A\Sigma A^T)$.
- Marginal distributions of any subset are normal (take sub-vector).
- Conditional distributions are normal (block matrix formulas).
- Uncorrelated components $\iff$ independent components.

**Uses:** Gaussian processes (Module 12), Kalman filtering, multivariate statistics, factor models.

---

## 6.15 Transformations Using Jacobians

For a 1-to-1 transformation $(X, Y) \to (U, V) = (g_1(x,y), g_2(x,y))$ with inverse $(x, y) = (h_1(u,v), h_2(u,v))$:

$$f_{U,V}(u, v) = f_{X,Y}(h_1(u,v), h_2(u,v)) \cdot |J|$$

where the **Jacobian** determinant is:
$$J = \det\begin{pmatrix} \frac{\partial x}{\partial u} & \frac{\partial x}{\partial v} \\ \frac{\partial y}{\partial u} & \frac{\partial y}{\partial v} \end{pmatrix}$$

> **Example.** $X, Y$ independent $\text{Exp}(1)$. Find the density of $(U, V) = (X+Y, X)$.
> - Inverse: $x = v$, $y = u - v$. Jacobian matrix $\begin{pmatrix} 0 & 1 \\ 1 & -1 \end{pmatrix}$, $|J| = |-1| = 1$.
> - $f_{U,V}(u,v) = e^{-v} e^{-(u-v)} \cdot 1 = e^{-u}$, for $0 < v < u$.
> - Marginal: $f_U(u) = \int_0^u e^{-u} dv = u e^{-u}$ — Gamma(2, 1). ✓ (sum of two Exponentials)

**Classic applications:** ratio of normals → Cauchy; polar coordinates → Rayleigh for $X^2 + Y^2$; chi-square via squares.

---

## 6.16 Dependence Measures (Beyond Correlation)

Pearson correlation measures **linear** dependence only. Real data often has non-linear structure.

- **Spearman's rank correlation:** Pearson correlation applied to ranks. Measures *monotone* association, robust to outliers.
- **Kendall's tau:** fraction of concordant minus discordant pairs.
- **Mutual information** (Module 14): captures *any* dependence, linear or not; 0 iff independent.
- **Tail dependence:** probability of joint extremes — key for finance risk.

> **Example.** $Y = X^2$ with $X$ symmetric: Pearson $\rho = 0$, but Spearman and mutual information detect the perfect dependence.

---

## 6.17 Copulas

A **copula** $C(u_1, \ldots, u_n)$ is a joint distribution on $[0,1]^n$ with uniform marginals. **Sklar's theorem:** any joint distribution $F(x_1, \ldots, x_n)$ can be written as

$$F(x_1, \ldots, x_n) = C\big(F_1(x_1), \ldots, F_n(x_n)\big)$$

*Copula = the dependence structure; marginals are separate.* This separation is what makes copulas powerful.

**Common copulas:**
- **Independence copula:** $C(u,v) = uv$.
- **Gaussian copula:** dependence of the normal family.
- **Clayton / Gumbel / Frank:** capture asymmetric tail dependence.

> **Example (finance).** Model two assets: marginals from historical data (maybe heavy-tailed), dependence via a Student-$t$ copula with tail dependence. The copula lets you mix marginals and dependence freely — a standard modern risk-management technique.

---

## 6.18 Worked Problems

**Problem 1.** Joint table: $p(1,1) = p(1,2) = p(2,1) = p(2,3) = 0.2$, $p(2,2) = 0.4$. Find marginals.
- $p_X(1) = 0.4$, $p_X(2) = 0.6$; $p_Y(1) = 0.2$, $p_Y(2) = 0.6$, $p_Y(3) = 0.2$. Sum check: all 1. ✓

**Problem 2.** $f(x,y) = 6x$ for $0 \le x \le 1$, $0 \le y \le 1-x$ (triangle). Verify it's a density; find $f_X(x)$.
- $\int_0^1 \int_0^{1-x} 6x\, dy\, dx = \int_0^1 6x(1-x) dx = 6\left(\frac12 - \frac13\right) = 1$. ✓
- $f_X(x) = \int_0^{1-x} 6x\, dy = 6x(1-x)$, i.e., $\text{Beta}(2,2)$.

**Problem 3.** $X \sim \text{Unif}(0,1)$, $Y = X^2$. Compute $\operatorname{Cov}(X,Y)$ and $\rho$.
- $E[X] = \frac12$, $E[XY] = E[X^3] = \frac14$, $\operatorname{Cov}(X, X^2) = \frac14 - \frac12 \cdot \frac13 = \frac14 - \frac16 = \frac{1}{12}$.
- $\rho = \frac{1/12}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(X^2)}}$. $\operatorname{Var}(X) = \frac{1}{12}$. $E[X^4] = \frac15$, $\operatorname{Var}(X^2) = \frac15 - \frac19 = \frac{4}{45}$.
- $\rho = \frac{1/12}{\sqrt{\frac{1}{12}\cdot \frac{4}{45}}} = \frac{1/12}{\sqrt{1/135}} = \frac{\sqrt{135}}{12} \approx 0.968$.

**Problem 4.** $X, Y$ independent $\text{Poisson}(\lambda_1), \text{Poisson}(\lambda_2)$. Show $X+Y \sim \text{Poisson}(\lambda_1 + \lambda_2)$.
- $P(X+Y = n) = \sum_{k=0}^n \frac{e^{-\lambda_1}\lambda_1^k}{k!}\frac{e^{-\lambda_2}\lambda_2^{n-k}}{(n-k)!} = \frac{e^{-(\lambda_1+\lambda_2)}}{n!}\sum_{k=0}^n \binom{n}{k}\lambda_1^k \lambda_2^{n-k} = \frac{e^{-(\lambda_1+\lambda_2)}(\lambda_1+\lambda_2)^n}{n!}$. ✓

**Problem 5.** $X_1, X_2 \sim \text{Unif}(0,1)$ i.i.d. Find $P(\min > 0.5)$ and $E[\max]$.
- $P(\min > 0.5) = P(X_1 > 0.5)^2 = 0.25$.
- $E[\max] = \frac{n}{n+1} = \frac23$.

---

## 6.19 Common Beginner Mistakes

1. **Thinking covariance 0 ⇒ independence** — only true for the normal family.
2. **Adding variances without checking dependence** — you forgot the $2\operatorname{Cov}$ term.
3. **Forgetting marginals must be computed by summing/integrating** the joint.
4. **Assuming $f_{X\mid Y}(x \mid y)$ integrates to 1** — it does, over $x$; not over $y$.
5. **Using Pearson correlation for nonlinear relationships** — use rank-based measures.
6. **Miscomputing Jacobians** — order matters and you need $|J|$.

---

## 6.20 Key Takeaways

- Joint PMF/PDF describes the full dependence structure; marginals sum/integrate one variable out.
- Conditional distributions: joint / marginal; conditional expectation $E[X \mid Y = y]$ is a function of $y$.
- Independence ⇔ joint factors into marginals.
- $\operatorname{Cov}(X,Y) = E[XY] - E[X]E[Y]$; $\rho = \frac{\operatorname{Cov}}{\sigma_X\sigma_Y} \in [-1,1]$.
- Variance of sums needs covariances; independent ⇒ additive variances.
- Convolution gives the distribution of sums; MGFs make it trivial (Module 8).
- Order statistics: max CDF = $F^n$, min CDF = $1-(1-F)^n$.
- Bivariate/multivariate normal: marginals, conditionals linear, uncorrelated ⇒ independent.
- Jacobians handle multidimensional transforms.
- Copulas separate dependence from marginals — the modern professional tool.

**Next:** Module 7 — Inequalities: bounding probabilities without exact distributions.
