# Module 12: Continuous-Time Stochastic Processes

> **Big Picture:** Now time is continuous. Two fundamental objects rule the field: the **Poisson process** (discrete events in continuous time — arrivals, earthquakes, defaults) and **Brownian motion** (continuous paths — stock prices, particle diffusion). Calculus *breaks* for Brownian motion — its paths are nowhere differentiable — which forces the creation of **Itô calculus**, the machinery behind option pricing, filtering, and modern finance. This is where probability meets real quantitative work.

---

## 12.1 The Poisson Process

A counting process $N_t$ = number of arrivals in $[0, t]$ is a **Poisson process with rate $\lambda$** if:

1. **$N_0 = 0$.**
2. **Independent increments:** for disjoint time intervals, increments are independent.
3. **Stationary increments:** $N_{t+s} - N_t \stackrel{d}{=} N_s$ (law depends only on length).
4. **$N_t \sim \text{Poisson}(\lambda t)$** for every $t$.

**Key facts:**
- $E[N_t] = \lambda t$, $\operatorname{Var}(N_t) = \lambda t$.
- **Inter-arrival times are i.i.d. Exponential($\lambda$)** — the memoryless property is the source of the independence.
- **Arrival times:** $T_n = \text{time of } n\text{-th arrival} \sim \text{Gamma}(n, \lambda)$.

> **Example.** Customers arrive at rate $\lambda = 5$/hour. In 2 hours: $N_2 \sim \text{Poisson}(10)$. Probability of at least 12 arrivals: $P(N_2 \ge 12) = 1 - \sum_{k=0}^{11} e^{-10}10^k/k! \approx 0.303$.

**Thinning:** split a Poisson process by independently routing each arrival to class A with prob $p$ (B with $1-p$) → the two class processes are *independent* Poisson($\lambda p$), Poisson($\lambda(1-p)$). This is why Poisson splits so conveniently in queues and risk models.

**Superposition:** independent Poisson($\lambda_1$) + Poisson($\lambda_2$) = Poisson($\lambda_1 + \lambda_2$).

---

## 12.2 Renewal Processes

A **renewal process** keeps the i.i.d. inter-arrival times but drops the exponential assumption. $S_n = \sum_{i=1}^n X_i$ (renewal epochs), $N_t = \max\{n : S_n \le t\}$.

**Renewal theorem:** as $t \to \infty$,
$$\frac{N_t}{t} \xrightarrow{a.s.} \frac{1}{\mu}, \qquad \mu = E[X_1]$$
and (under regularity) $E[N_t] \approx \frac{t}{\mu} + \text{constant}$.

> **Example.** Light bulbs with i.i.d. lifetimes (not exponential) replaced forever: long-run replacements per hour = $1/E[\text{lifetime}]$.

---

## 12.3 Continuous-Time Markov Chains (CTMC)

States change at random times; holding times are exponential (memoryless), and jumps use a transition rule.

**Generator matrix $Q$:** $Q_{ij}$ = rate of jumping $i \to j$ (for $i \ne j$), $Q_{ii} = -\sum_{j\ne i} Q_{ij}$.

- Holding time in state $i$: $\text{Exp}(-Q_{ii})$.
- Next state chosen with probability $\frac{Q_{ij}}{-Q_{ii}}$.

**Kolmogorov equations:**
- **Forward:** $P'(t) = P(t) Q$.
- **Backward:** $P'(t) = Q P(t)$.
- Solution: $P(t) = e^{Qt} = \sum_k \frac{(Qt)^k}{k!}$.

**Stationary distribution:** $\pi Q = 0$ (analogue of $\pi P = \pi$).

> **Example.** Two-state CTMC with rates $q_{01} = \alpha$, $q_{10} = \beta$: stationary $\pi = (\beta/(\alpha+\beta), \alpha/(\alpha+\beta))$. This models e.g. machine up/down with failure rate $\alpha$, repair rate $\beta$.

---

## 12.4 Birth–Death Processes

A CTMC on $\{0, 1, 2, \ldots\}$ where only $\pm 1$ transitions happen: birth rates $\lambda_i$, death rates $\mu_i$.

- **Balance equations:** $\pi_i \lambda_i = \pi_{i+1} \mu_{i+1}$ (flow balance).
- **Stationary distribution** (if exists):
  $$\pi_i = \pi_0 \prod_{k=0}^{i-1} \frac{\lambda_k}{\mu_{k+1}}, \qquad \pi_0 \text{ from normalization}$$

**Stability condition** (for constant rates): $\lambda < \mu$ needed for a stationary distribution to exist (otherwise the population grows forever).

> **Example (M/M/1 queue, §12.5).** $\lambda_i = \lambda$, $\mu_i = \mu$: $\pi_i = (1-\rho)\rho^i$ with $\rho = \lambda/\mu < 1$ — geometric queue length distribution.

---

## 12.5 Queueing Processes

**Kendall notation: A/B/c/K** — arrival process / service process / servers / capacity.

- **M/M/1:** Poisson arrivals (rate $\lambda$), exponential service (rate $\mu$), 1 server.
- **M/M/c:** $c$ servers.
- **M/G/1:** general service distribution.
- **G/G/1:** fully general.

**M/M/1 results** (traffic intensity $\rho = \lambda/\mu < 1$):
- Utilization $= \rho$.
- $L$ (avg in system) $= \frac{\rho}{1-\rho}$; $L_q$ (in queue) $= \frac{\rho^2}{1-\rho}$.
- **Little's law:** $L = \lambda W$ (avg number = arrival rate × avg time in system). *Almost universally true.*

> **Example.** $\lambda = 2$/min, $\mu = 3$/min → $\rho = 2/3$. $L = \frac{2/3}{1/3} = 2$ customers; $W = L/\lambda = 1$ minute in system.

---

## 12.6 Stationary and Independent Increments

Two structural properties used throughout:

- **Independent increments:** increments over disjoint intervals are independent.
- **Stationary increments:** the increment over $[s, t]$ depends only on $t - s$.

Together they characterize the **Lévy processes** — the broad family containing:
- Poisson process (jumps, discrete) — rate $\lambda$.
- Brownian motion (continuous) — drift $\mu$, variance $\sigma^2$.
- More general Lévy processes with jumps.

**Lévy–Khintchine formula:** the characteristic function of any Lévy process has a canonical form involving drift, diffusion, and a jump measure — one function describes the whole process.

> **Example.** Compound Poisson process $X_t = \sum_{i=1}^{N_t} J_i$ (Poisson arrivals, i.i.d. jump sizes $J_i$) — the classic risk-process model in insurance (claims accumulate over time).

---

## 12.7 Brownian Motion (Wiener Process)

A process $(B_t)_{t \ge 0}$ is **standard Brownian motion** if:
1. $B_0 = 0$.
2. **Independent increments.**
3. **Stationary increments:** $B_{t+s} - B_t \sim N(0, s)$.
4. **Continuous paths:** $t \mapsto B_t$ is continuous.

**Key consequences:**
- $E[B_t] = 0$, $\operatorname{Var}(B_t) = t$, $\operatorname{Cov}(B_s, B_t) = \min(s, t)$.
- **Paths are nowhere differentiable** — rougher than any function of bounded variation. (Their quadratic variation is $t$: $\sum (B_{t_k} - B_{t_{k-1}})^2 \to t$.)
- **Self-similarity:** $B_{ct}/\sqrt{c} \stackrel{d}{=} B_t$.
- **Martingale:** $B_t$ is a martingale; so is $B_t^2 - t$.

**Existence** (Wiener): via Kolmogorov's extension theorem + continuity theorem (Kolmogorov–Čentsov) on the finite-dimensional Gaussian laws.

> **Example (scaling of fluctuations).** $B_t$ scales like $\sqrt{t}$ — "random diffusion." This is why $\sqrt{n}$ appears everywhere in CLT-type results: Brownian motion *is* the continuous-time limit of random walks (Donsker's invariance principle: $S_{\lfloor nt \rfloor}/\sqrt{n} \Rightarrow B_t$).

---

## 12.8 Gaussian Processes

A process $X_t$ is **Gaussian** if every finite-dimensional vector $(X_{t_1}, \ldots, X_{t_k})$ is multivariate normal.

A Gaussian process is completely determined by:
- **Mean function** $m(t) = E[X_t]$.
- **Covariance kernel** $K(s, t) = \operatorname{Cov}(X_s, X_t)$.

> **Example.** Brownian motion: $m(t) = 0$, $K(s,t) = \min(s,t)$. A GP with mean 0 and kernel $e^{-|s-t|/\ell}$ = Ornstein–Uhlenbeck-type stationary GP.

**Uses:** machine learning (Gaussian process regression — priors over functions), signal processing, geostatistics (kriging).

---

## 12.9 Covariance Kernels

The covariance kernel $K(s,t)$ must be **positive semi-definite**: for all $t_1, \ldots, t_n$ and constants $a_i$,
$$\sum_{i,j} a_i a_j K(t_i, t_j) \ge 0$$

**Common kernels:**
- $K(s,t) = \sigma^2 \min(s,t)$ (Brownian motion).
- $K(s,t) = \sigma^2 e^{-|s-t|/\ell}$ (squared-exponential-ish, smooth stationary).
- $K(s,t) = \sigma^2 \exp\left(-\frac{(s-t)^2}{2\ell^2}\right)$ (RBF — smooth, infinitely differentiable samples).

Mercer's theorem: kernels ↔ eigenfunctions/features; this is the link between GPs and reproducing kernel Hilbert spaces (RKHS).

---

## 12.10 Stationary Processes

A process is **stationary** (strictly) if its finite-dimensional laws are shift-invariant:
$$(X_{t_1}, \ldots, X_{t_k}) \stackrel{d}{=} (X_{t_1 + h}, \ldots, X_{t_k + h}) \quad \forall h$$

**Wide-sense stationary (WSS):** mean constant, $E[X_t X_{t+\tau}]$ depends only on $\tau$. Most engineering work uses WSS.

**Spectral representation:** WSS processes have a spectral density $S(\omega)$ = Fourier transform of the autocorrelation. Frequencies, not time points, become the natural coordinates.

**Ornstein–Uhlenbeck process** (the stationary "mean-reverting" Gaussian): $dX_t = \theta(\mu - X_t)dt + \sigma dB_t$; stationary variance $\sigma^2/(2\theta)$. Models interest rates (Vasicek), temperature, volatility.

---

## 12.11 White Noise

**White noise** is a (generalized) process whose values at different times are uncorrelated — flat spectrum, $S(\omega) = \text{const}$.

- Strictly, no ordinary process has independent identical values at all times with finite variance on a continuum; white noise is interpreted as a *distribution*: formally $dB_t/dt$.
- The integral of white noise is Brownian motion: $\int_0^t \xi_s\, ds = B_t$.

> **In practice:** "add white noise" = add independent shocks with constant spectrum; the discrete-time version is i.i.d. noise.

---

## 12.12 Ergodic Theory: Introduction

**Ergodic theory** studies long-run time averages for stationary (possibly deterministic) dynamical systems.

**Birkhoff's ergodic theorem:** for a stationary process, if $E|X_0| < \infty$,
$$\frac{1}{n}\sum_{k=0}^{n-1} X_k \xrightarrow{a.s.} E[X_0 \mid \mathcal{I}]$$
where $\mathcal{I}$ = the invariant $\sigma$-algebra. If the process is **ergodic** (trivial invariant $\sigma$-algebra), the limit is the constant $E[X_0]$:

*Time averages converge to space averages* — the LLN for stationary processes.

> **Example.** The fraction of time a Markov chain spends in state $i$ converges to $\pi_i$ — exactly the Markov chain ergodicity of Module 11, now viewed through the dynamical-system lens. Mixing (Module 11) implies ergodicity.

---

## 12.13 Markov Semigroups

A Markov process has a **semigroup** $(P_t)$ of transition operators:
$$(P_t f)(x) = E[f(X_t) \mid X_0 = x]$$

**Semigroup property:** $P_{t+s} = P_t P_s$ (Chapman–Kolmogorov in operator form).

**Feller property / strong continuity:** $P_t f \to f$ as $t \to 0$ for bounded continuous $f$ — a regularity condition guaranteeing the semigroup is "nice."

> **Example.** For Brownian motion, $(P_t f)(x) = \int f(y) \frac{1}{\sqrt{2\pi t}} e^{-(y-x)^2/2t} dy$ — the heat semigroup (Gaussian convolution).

---

## 12.14 Generators (Infinitesimal Generators)

The **generator** $A$ is the "derivative at $t=0$" of the semigroup:
$$A f = \lim_{t \to 0} \frac{P_t f - f}{t}$$

- **Brownian motion:** $A f = \frac12 f''$ (half the Laplacian).
- **Brownian with drift $\mu$, volatility $\sigma$:** $A f = \mu f' + \frac{\sigma^2}{2} f''$.
- **Poisson process:** $A f(x) = \lambda(f(x+1) - f(x))$.
- **Birth–death/CTMC:** $A f(i) = \sum_j Q_{ij}(f(j) - f(i))$.

**Why generators matter:**
- **Kolmogorov backward equation:** $\partial_t u = A u$.
- **Dynkin's formula** ($E[f(X_\tau)] - f(x) = E[\int_0^\tau Af(X_s) ds]$) — the continuous-time analogue of the hitting-equation trick (Module 11).
- **Feynman–Kac:** expectations of functionals ↔ PDEs: $E[e^{-\int r ds} g(X_T)]$ solves a parabolic PDE with generator $A - r$.

> **Example (Feynman–Kac in finance):** the price of a claim equals a PDE solution. This is exactly how Black–Scholes is derived as a PDE, and how option prices connect to SDEs.

---

## 12.15 Itô Calculus: Introduction

Brownian motion is too rough for classical calculus — paths have infinite variation. We need a new integral.

**Itô integral:** for an adapted process $H_t$,
$$\int_0^T H_t\, dB_t = \lim_{n} \sum_i H_{t_i}(B_{t_{i+1}} - B_{t_i})$$

**Crucial feature:** evaluate $H$ at the *left* endpoint (non-anticipating) — this makes the Itô integral a **martingale**:
$$E\left[\int_0^T H_t dB_t\right] = 0$$

**Itô isometry:** $E\left[\left(\int_0^T H_t dB_t\right)^2\right] = \int_0^T E[H_t^2] dt$ — the fundamental computational identity.

**Quadratic variation:** $(dB_t)^2 = dt$ — informally, the "square of $dB$" behaves like $dt$. This single fact explains why Itô's lemma differs from the chain rule.

> **Why not ordinary (Riemann–Stieltjes) integration?** Brownian paths have infinite variation; the choice of left vs right endpoints genuinely changes the value — the Itô convention (left) is the martingale-preserving one, which is what economics/filtering need.

---

## 12.16 Stochastic Differential Equations (SDEs)

An **SDE** is an equation of the form
$$dX_t = b(t, X_t)\, dt + \sigma(t, X_t)\, dB_t$$

*Meaning* (rigorously): $X_t = X_0 + \int_0^t b(s, X_s)ds + \int_0^t \sigma(s, X_s) dB_s$ (Itô integrals).

- $b$ = **drift** (deterministic rate of change).
- $\sigma$ = **diffusion** (volatility).
- Under Lipschitz growth conditions, a **unique strong solution** exists.

**Classic examples:**
- **Geometric Brownian motion:** $dS_t = \mu S_t dt + \sigma S_t dB_t$ → $S_t = S_0 e^{(\mu - \sigma^2/2)t + \sigma B_t}$ — the Black–Scholes model. Note the $-\sigma^2/2$ correction: *Itô's lemma, not ordinary calculus!*
- **Ornstein–Uhlenbeck:** $dX_t = \theta(\mu - X_t)dt + \sigma dB_t$ — mean-reverting.
- **Square-root (CIR):** $dX_t = \kappa(\theta - X_t)dt + \sigma\sqrt{X_t} dB_t$ — interest rates, Heston volatility.

---

## 12.17 Itô's Lemma

The stochastic chain rule — the *most important tool in stochastic calculus*.

For $X_t$ given by the SDE above and $f$ smooth:

$$df(X_t) = f'(X_t)\, dX_t + \frac12 f''(X_t)\, (dX_t)^2$$

With $(dX_t)^2 = \sigma^2(t, X_t) dt$, this becomes:

$$\boxed{df(X_t) = \left[f'(X_t) b(t,X_t) + \frac12 f''(X_t)\sigma^2(t,X_t)\right] dt + f'(X_t)\sigma(t,X_t)\, dB_t}$$

**In words:** the deterministic chain rule ($f'\, dX$) plus a *convexity correction* $\frac12 f'' \sigma^2 dt$ coming from quadratic variation.

> **Example ($\ln S_t$ for GBM).** $f(S) = \ln S$, $f' = 1/S$, $f'' = -1/S^2$, $\sigma(S) = \sigma S$:
> $$d\ln S_t = \frac{1}{S_t}(\mu S_t dt + \sigma S_t dB_t) - \frac12 \frac{1}{S_t^2}\sigma^2 S_t^2 dt = \left(\mu - \frac{\sigma^2}{2}\right)dt + \sigma dB_t$$
> Integrating: $\ln S_T = \ln S_0 + (\mu - \sigma^2/2)T + \sigma B_T$. *The $-\sigma^2/2$ is real and economically essential* — it's why "expected return" $\mu$ differs from the "geometric growth rate."

---

## 12.18 Girsanov Theorem: Introduction

**Girsanov's theorem:** a change of probability measure can remove drift. If $X_t = B_t + \int_0^t \theta_s ds$, there exists an equivalent measure $\tilde{P}$ (with density process $\frac{d\tilde P}{dP}\big|_{\mathcal{F}_t} = e^{-\int_0^t \theta_s dB_s - \frac12\int_0^t \theta_s^2 ds}$, itself an exponential martingale) under which $X_t$ is standard Brownian motion.

*"Drift is a matter of perspective — under a cleverly chosen measure, the process becomes a martingale."*

> **Why it matters (finance):** the Black–Scholes derivation uses exactly this. Under the **risk-neutral measure** $\mathbb{Q}$, the discounted stock price $\tilde S_t = e^{-rt}S_t$ becomes a martingale, so option prices are $\mathbb{E}^{\mathbb Q}[\text{payoff}]$ — no need to know real-world growth rates $\mu$, only the risk-free rate $r$ and volatility $\sigma$. Girsanov is the theorem that makes risk-neutral pricing rigorous.

---

## 12.19 Financial Probability Models

The applied summit of this module:

- **Black–Scholes model:** $dS_t = \mu S_t dt + \sigma S_t dB_t$. Under $\mathbb{Q}$: $dS_t = rS_t dt + \sigma S_t dB_t^{\mathbb{Q}}$.
- **European call price:** $C = S_0\Phi(d_1) - Ke^{-rT}\Phi(d_2)$,
  $$d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}, \qquad d_2 = d_1 - \sigma\sqrt{T}$$
- **Hedging:** a dynamic portfolio (delta hedging) replicates the option; no arbitrage ⇒ price = replication cost.
- **Volatility surfaces:** real markets don't fit Black–Scholes exactly — smiles/skews reveal jumps, stochastic volatility (Heston), and local volatility models.

> **Example.** $S_0 = 100$, $K = 105$, $r = 0.05$, $\sigma = 0.2$, $T = 1$:
> $d_1 = \frac{\ln(100/105) + (0.05 + 0.02)}{0.2} = \frac{-0.0488 + 0.07}{0.2} = 0.106$, $d_2 = 0.106 - 0.2 = -0.094$.
> $C \approx 100(0.542) - 105e^{-0.05}(0.4625) \approx 54.2 - 46.18 = 8.02$.

---

## 12.20 Worked Problems

**Problem 1.** Poisson process, rate 3/min. $P(\text{3 arrivals in 2 minutes}) = \frac{e^{-6}6^3}{3!} = \frac{216e^{-6}}{6} = 36e^{-6} \approx 0.089$.

**Problem 2.** For Brownian motion: $\operatorname{Cov}(B_s, B_t) = \min(s,t)$. Verify via independent increments for $s < t$: $\operatorname{Cov}(B_s, B_t) = \operatorname{Cov}(B_s, B_s + (B_t - B_s)) = s + 0 = s$. ✓

**Problem 3.** M/M/1 with $\lambda = 4$, $\mu = 5$: $\rho = 0.8$, $L = 4$, $W = 1$ minute, $P(\text{queue empty}) = 1 - \rho = 0.2$.

**Problem 4.** Use Itô's lemma on $f(x) = x^2$ with $X_t = B_t$:
- $df = 2B_t dB_t + \frac12 \cdot 2 \cdot dt = 2B_t dB_t + dt$, so $B_t^2 = 2\int_0^t B_s dB_s + t$ ⇒ $\int_0^t B_s dB_s = (B_t^2 - t)/2$. ✓ (Check: $B_t^2 - t$ is a martingale.)

**Problem 5.** GBM solution check: $dS = \mu S dt + \sigma S dB$ with $S_t = S_0 e^{(\mu - \sigma^2/2)t + \sigma B_t}$ — apply Itô to $f(t, B_t) = S_0 e^{(\mu-\sigma^2/2)t + \sigma B_t}$ and confirm you recover the SDE.

---

## 12.21 Common Beginner Mistakes

1. **Using the ordinary chain rule on Brownian motion** — must use Itô's lemma (the $\frac12 f''\sigma^2 dt$ term).
2. **Believing $E[N_t] = \lambda t$ means arrivals happen every $1/\lambda$** — exponential inter-arrival times are random.
3. **Thinking Brownian paths are differentiable** — they are nowhere differentiable; quadratic variation is $t$.
4. **Forgetting $B_t$ has variance $t$, not $1$** — volatility grows with $\sqrt{t}$.
5. **Mixing real-world drift with risk-neutral drift** — Girsanov changes $\mu$ to $r$.
6. **Applying Little's law without stability** ($\rho < 1$) — infinite queues otherwise.

---

## 12.22 Key Takeaways

- Poisson process: independent stationary increments, Poisson counts, exponential inter-arrivals, thinning/superposition.
- Renewal processes: general i.i.d. inter-arrivals; long-run rate $1/E[X]$.
- CTMCs: generator $Q$, Kolmogorov equations, $\pi Q = 0$; birth–death processes with balance equations.
- Queueing: M/M/1 formulas, Little's law $L = \lambda W$.
- Brownian motion: continuous, nowhere differentiable, martingale, scaling $\sqrt t$.
- Gaussian processes: determined by mean + covariance kernel (PSD).
- Stationary processes, spectral density, white noise, OU process.
- Ergodic theorem: time averages → space averages.
- Markov semigroups, generators, Feynman–Kac.
- Itô calculus: Itô integral is a martingale, Itô isometry, quadratic variation.
- SDEs, GBM, Itô's lemma (the $-\sigma^2/2$ correction), Girsanov, Black–Scholes.

**Next:** Module 13 — Bayesian probability and decision theory.
