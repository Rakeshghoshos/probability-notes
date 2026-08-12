# Module 8: Generating Functions and Transforms

> **Big Picture:** Generating functions are the "superpower" of probability. They pack an entire distribution into a single function, turn sums of random variables into *products* of functions (transforming convolution into algebra), and read off moments by differentiation. The characteristic function is so powerful that it's the standard tool for proving the Central Limit Theorem and other deep results. This module is where probability becomes algebraically elegant.

---

## 8.1 Probability Generating Function (PGF)

For a **non-negative integer-valued** RV $X$:

$$\boxed{G_X(s) = E[s^X] = \sum_{k=0}^{\infty} p_k\, s^k} \qquad \text{where } p_k = P(X = k)$$

**Key facts:**
- $G_X(1) = \sum p_k = 1$.
- The PGF **uniquely determines** the distribution: $p_k = \frac{G^{(k)}(0)}{k!}$ (Taylor coefficient extraction).
- **Moments:** $E[X] = G'(1)$, $E[X(X-1)] = G''(1)$ (factorial moments). Then $\operatorname{Var}(X) = G''(1) + G'(1) - (G'(1))^2$.

> **Example (Bernoulli).** $G(s) = (1-p) + ps$. Then $G'(s) = p$, $G'(1) = p = E[X]$ ✓; $G'' = 0$; $\operatorname{Var} = 0 + p - p^2 = p(1-p)$ ✓.

> **Example (Poisson).** $G(s) = \sum_k \frac{e^{-\lambda}\lambda^k}{k!} s^k = e^{-\lambda} e^{\lambda s} = e^{\lambda(s-1)}$.
> - $E[X] = G'(1) = \lambda e^{\lambda(s-1)}|_{s=1} = \lambda$ ✓.
> - $G''(1) = \lambda^2$, so $\operatorname{Var} = \lambda^2 + \lambda - \lambda^2 = \lambda$ ✓.

---

## 8.2 Moment Generating Function (MGF)

For **any** RV with all moments:

$$\boxed{M_X(t) = E[e^{tX}] = \begin{cases} \sum_x e^{tx} p(x) & \text{discrete} \\ \int e^{tx} f(x)\, dx & \text{continuous} \end{cases}}$$

**Moments by Taylor expansion:**
$$M_X(t) = 1 + E[X]t + \frac{E[X^2]}{2!} t^2 + \frac{E[X^3]}{3!} t^3 + \cdots$$
so
$$\boxed{E[X^n] = M_X^{(n)}(0)}$$

> **Example (standard normal).** $Z \sim N(0,1)$:
> $$M_Z(t) = \int_{-\infty}^{\infty} \frac{1}{\sqrt{2\pi}} e^{tx} e^{-x^2/2} dx = e^{t^2/2}$$
> (Complete the square: $tx - x^2/2 = -(x-t)^2/2 + t^2/2$.)
> - $E[Z] = M'(0) = 0$ ✓, $E[Z^2] = M''(0) = 1$ ✓, $E[Z^4] = 3$ (fourth moment of normal).

> **Example (exponential).** $M_X(t) = \frac{\lambda}{\lambda - t}$ for $t < \lambda$. $E[X] = \frac{1}{\lambda}$ ✓, $E[X^2] = \frac{2}{\lambda^2}$, so $\operatorname{Var} = \frac{1}{\lambda^2}$ ✓.

**Caveat:** MGF may not exist (infinite) for heavy-tailed distributions (e.g., lognormal, Cauchy). Use the characteristic function (§8.3), which *always* exists.

---

## 8.3 Characteristic Function (CF)

$$\boxed{\phi_X(t) = E[e^{itX}]} \qquad i = \sqrt{-1}$$

**Why it's the ultimate tool:**
- **Always exists** — $|e^{itx}| = 1$, so the expectation is bounded.
- Uniquely determines the distribution (inversion formula, §8.6).
- Works for all distributions including those without moments.

> **Example (normal).** $X \sim N(\mu, \sigma^2)$: $\phi_X(t) = e^{i\mu t - \sigma^2 t^2/2}$.
> **Example (Cauchy).** $\phi_X(t) = e^{-|t|}$ — CF exists even though the distribution has no mean!

---

## 8.4 Laplace Transform

For non-negative $X$:
$$\mathcal{L}_X(s) = E[e^{-sX}] = \int_0^\infty e^{-sx} f(x)\, dx, \qquad s \ge 0$$

Related to the MGF by $\mathcal{L}_X(s) = M_X(-s)$. Used heavily in reliability (lifetime distributions), queueing theory (Laplace–Stieltjes), and the study of sums.

---

## 8.5 Cumulants

The **cumulant generating function**:
$$K_X(t) = \ln M_X(t)$$

Its Taylor coefficients are the **cumulants** $\kappa_n = K^{(n)}(0)$:
$$K_X(t) = \kappa_1 t + \frac{\kappa_2}{2!}t^2 + \frac{\kappa_3}{3!}t^3 + \cdots$$

**First cumulants:**
- $\kappa_1 = E[X]$ (mean).
- $\kappa_2 = \operatorname{Var}(X)$ (variance).
- $\kappa_3 = E[(X-\mu)^3]$ (third central moment = skewness numerator).
- $\kappa_4 = $ fourth central moment $- 3\sigma^4$ (excess kurtosis numerator).

**Crucial property:** for independent $X, Y$, **cumulants add**:
$$\kappa_n(X + Y) = \kappa_n(X) + \kappa_n(Y)$$

This is why cumulants are the natural language for sums and for characterizing distributions (e.g., normal = all cumulants beyond 2 vanish).

---

## 8.6 Inversion Formula

Recover the distribution from its characteristic function:

**Discrete:** $p_k = \frac{1}{2\pi}\int_{-\pi}^{\pi} e^{-itk}\phi_X(t)\, dt$.

**Continuous:** $f(x) = \frac{1}{2\pi}\int_{-\infty}^{\infty} e^{-itx}\phi_X(t)\, dt$ (under regularity conditions).

> **Example.** Show $\phi_X(t) = e^{-|t|}$ corresponds to the Cauchy density:
> $$\frac{1}{2\pi}\int_{-\infty}^{\infty} e^{-itx} e^{-|t|} dt = \frac{1}{\pi(1+x^2)}$$
> — the classic Fourier pair. Inversion is how you prove "CF determines the distribution" and how tables of transforms are built.

---

## 8.7 Uniqueness Theorem

**If two random variables have the same characteristic function (or MGF/PGF), they have the same distribution.**

$$M_X(t) = M_Y(t) \ \forall t \ \Rightarrow \ X \stackrel{d}{=} Y \qquad \text{(same for } \phi, G)$$

> **Why it matters:** if you compute an MGF and recognize it as, say, $e^{t^2/2}$, then the variable *is* standard normal. This "match the MGF" trick solves endless problems: "find the distribution of $aX + b$", "find the sum of two gammas", etc.

---

## 8.8 Convolution Theorem

The single most useful result in this module:

$$\text{For independent } X, Y:\quad M_{X+Y}(t) = M_X(t)\, M_Y(t)$$

$$G_{X+Y}(s) = G_X(s)\, G_Y(s) \qquad \phi_{X+Y}(t) = \phi_X(t)\, \phi_Y(t)$$

*Sums become products; convolution becomes multiplication.*

> **Example 1 (normal).** $X \sim N(\mu_1, \sigma_1^2)$, $Y \sim N(\mu_2, \sigma_2^2)$ independent.
> $$M_{X+Y}(t) = e^{\mu_1 t + \sigma_1^2 t^2/2}\, e^{\mu_2 t + \sigma_2^2 t^2/2} = e^{(\mu_1+\mu_2)t + (\sigma_1^2+\sigma_2^2)t^2/2}$$
> ⇒ $X + Y \sim N(\mu_1 + \mu_2, \sigma_1^2 + \sigma_2^2)$. *One line instead of a double integral.*

> **Example 2 (Poisson).** $X, Y$ independent Poisson($\lambda_1$), Poisson($\lambda_2$):
> $$G_{X+Y}(s) = e^{\lambda_1(s-1)} e^{\lambda_2(s-1)} = e^{(\lambda_1+\lambda_2)(s-1)}$$
> ⇒ $X + Y \sim \text{Poisson}(\lambda_1+\lambda_2)$. ✓ (matches Module 6 convolution.)

> **Example 3 (binomial → normal limit).** $S_n = \sum X_i$, $X_i$ i.i.d. Bernoulli($p$): $G(s) = [(1-p) + ps]^n$ ⇒ Binomial($n,p$). ✓

---

## 8.9 Continuity Theorem (Lévy's Theorem)

**If $\phi_{X_n}(t) \to \phi_X(t)$ pointwise for all $t$ (continuous at 0), then $X_n$ converges in distribution to $X$.**

This is the *easy path* to the Central Limit Theorem: instead of showing CDFs converge, just show the characteristic functions converge. Normalize $S_n$, compute the CF, take the limit, recognize $e^{-t^2/2}$ — done. (Module 9 walks through this.)

> **Example (the CLT skeleton).** $S_n = \sum_{i=1}^n X_i$, $X_i$ i.i.d., mean 0, variance 1. Then $Z_n = S_n/\sqrt{n}$ has
> $$\phi_{Z_n}(t) = \left[\phi_X\left(\frac{t}{\sqrt{n}}\right)\right]^n \to e^{-t^2/2}$$
> using the expansion $\phi_X(u) = 1 - \frac{u^2}{2} + o(u^2)$ and $(1 - a/n)^n \to e^{-a}$. Hence $Z_n \Rightarrow N(0,1)$. ✓

---

## 8.10 Summary of Transforms

| Transform | Definition | Exists always? | Best for |
|---|---|---|---|
| PGF $G_X(s)$ | $E[s^X]$, integer $X \ge 0$ | Yes (for integer-valued) | Discrete distributions, branching processes |
| MGF $M_X(t)$ | $E[e^{tX}]$ | No (may diverge) | Moments, sums, Normal/Poisson/Gamma |
| CF $\phi_X(t)$ | $E[e^{itX}]$ | **Yes, always** | Limit theorems, heavy-tailed variables |
| Laplace $\mathcal{L}(s)$ | $E[e^{-sX}]$, $X\ge0$ | Yes | Reliability, queues |

**The MGF for common distributions:**

| Distribution | MGF $M_X(t)$ |
|---|---|
| Bernoulli($p$) | $(1-p) + pe^t$ |
| Binomial($n,p$) | $((1-p)+pe^t)^n$ |
| Poisson($\lambda$) | $e^{\lambda(e^t - 1)}$ |
| Geometric($p$) | $\frac{pe^t}{1 - (1-p)e^t}$ |
| Exponential($\lambda$) | $\frac{\lambda}{\lambda - t}$ |
| Gamma($\alpha,\lambda$) | $\left(\frac{\lambda}{\lambda-t}\right)^\alpha$ |
| Normal($\mu,\sigma^2$) | $e^{\mu t + \sigma^2 t^2/2}$ |

---

## 8.11 Worked Problems

**Problem 1.** $X \sim \text{Gamma}(r, \lambda)$, $Y \sim \text{Gamma}(s, \lambda)$ independent. Find distribution of $X + Y$.
- $M_{X+Y}(t) = \left(\frac{\lambda}{\lambda-t}\right)^r \left(\frac{\lambda}{\lambda-t}\right)^s = \left(\frac{\lambda}{\lambda-t}\right)^{r+s}$ ⇒ $\text{Gamma}(r+s, \lambda)$. ✓

**Problem 2.** Use the MGF to compute $E[X]$ and $\operatorname{Var}(X)$ for $X \sim \text{Poisson}(\lambda)$.
- $M'(t) = \lambda e^{\lambda(e^t-1)} e^t$, $M'(0) = \lambda$.
- $M''(t) = \lambda e^t M'(t)$-style derivative gives $M''(0) = \lambda^2 + \lambda$; $\operatorname{Var} = \lambda^2+\lambda-\lambda^2 = \lambda$. ✓

**Problem 3.** The MGF of $Y = aX + b$ in terms of $M_X$:
- $M_Y(t) = E[e^{t(aX+b)}] = e^{bt} M_X(at)$. Example: $Z = (X-\mu)/\sigma$ for $X \sim N(\mu,\sigma^2)$: $M_Z(t) = e^{-\mu t/\sigma} e^{\mu t/\sigma + \sigma^2 t^2/(2\sigma^2)} = e^{t^2/2}$. ✓

**Problem 4.** Sum of a Poisson number of Bernoulli's (compound distribution). If $N \sim \text{Poisson}(\lambda)$ and given $N$, the $X_i$ are i.i.d. Bernoulli($p$), then $S = \sum_{i=1}^N X_i$ has $G_S(s) = E[G_X(s)^N] = e^{\lambda(G_X(s)-1)} = e^{\lambda((1-p)+ps - 1)} = e^{\lambda p (s-1)}$ ⇒ $S \sim \text{Poisson}(\lambda p)$. This "random sum" trick underlies thinning.

**Problem 5.** Prove: if $X$ has all cumulants $\kappa_n = 0$ for $n \ge 3$, then $X$ is normal.
- $K(t) = \mu t + \frac{\sigma^2}{2}t^2$ ⇒ $M(t) = e^{\mu t + \sigma^2 t^2/2}$ ⇒ $X \sim N(\mu, \sigma^2)$. (Uniqueness + normal MGF.)

---

## 8.12 Common Beginner Mistakes

1. **Confusing PGF, MGF, CF, Laplace** — PGF only for integer-valued; CF always exists; MGF may not.
2. **Forgetting the factorial moment correction** — $\operatorname{Var}$ uses $E[X(X-1)] = G''(1)$, then adjust.
3. **Evaluating moments at the wrong $t$** — moments come from derivatives at $t = 0$.
4. **Multiplying MGFs for dependent variables** — the convolution theorem requires *independence*.
5. **Treating MGF convergence as harmless** — the domain matters (e.g., exponential $t < \lambda$).
6. **Assuming a distribution from matching just one moment** — uniqueness needs the *whole* function.

---

## 8.13 Key Takeaways

- PGF $G(s) = E[s^X]$; MGF $M(t) = E[e^{tX}]$; CF $\phi(t) = E[e^{itX}]$; Laplace $E[e^{-sX}]$.
- Moments: $E[X^n] = M^{(n)}(0)$; $p_k = G^{(k)}(0)/k!$.
- Independent sums: transforms multiply (convolution theorem).
- Cumulants add under independent sums; normal ⇔ cumulants vanish beyond order 2.
- Uniqueness: same CF/MGF/PGF ⇒ same distribution.
- Continuity theorem: CF convergence ⇒ convergence in distribution ⇒ CLT proof.
- CF is the universal tool — always exists, even for Cauchy.

**Next:** Module 9 — Limit theorems: where probability becomes deep.
