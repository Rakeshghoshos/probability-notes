# Module 15: Computational Probability

> **Big Picture:** Many probability problems — especially Bayesian posteriors, high-dimensional integrals, and stochastic processes — cannot be solved with pen and paper. **Simulation and Monte Carlo methods** replace exact math with randomness: run many random trials and let averages estimate the answers. This module covers sampling (how to draw random values from a distribution), Monte Carlo estimation, and the big one: **MCMC** (Markov Chain Monte Carlo), which makes modern Bayesian statistics possible.

---

## 15.1 Simulation of Random Variables

Computers generate **pseudo-random** uniform numbers $U \sim \text{Unif}(0,1)$ (deterministic but statistically uniform). Every other random variable is built from these.

**Recipe:**
1. Draw $U_1, U_2, \ldots \sim \text{Unif}(0,1)$.
2. Transform them (inverse transform, Box–Muller, composition, rejection...) to get the target distribution.

> **Example.** Bernoulli($p$): $X = 1$ if $U < p$ else $0$. Binomial($n, p$) = sum of $n$ Bernoullis. Poisson($\lambda$): sum exponentials until exceeding 1 (or use Knuth's algorithm). Normal: Box–Muller $\sqrt{-2\ln U_1}\cos(2\pi U_2)$.

---

## 15.2 Inverse Transform Sampling

The master technique for any distribution with a tractable quantile function $F^{-1}$:

$$X = F^{-1}(U), \qquad U \sim \text{Unif}(0,1)$$

**Why it works:** if $U \sim \text{Unif}(0,1)$, then $P(F^{-1}(U) \le x) = P(U \le F(x)) = F(x)$.

> **Example.** Exponential: $F(x) = 1 - e^{-\lambda x}$, so $F^{-1}(u) = -\frac{\ln(1-u)}{\lambda}$. Sample: $X = -\frac{\ln U}{\lambda}$ (using $1-U$ vs $U$ doesn't matter).
>
> **Example.** Discrete: split $[0,1)$ into segments of length $p_k$; $U$ falls into the segment corresponding to its value. This is how categorical samplers work.

**Limitation:** you need $F^{-1}$ in closed form. Normal, gamma, etc., need other methods.

---

## 15.3 Rejection Sampling

For densities $f$ you can evaluate but not sample directly. Use an easy **proposal** density $g$ with $f(x) \le M g(x)$ for all $x$ (the "envelope").

**Algorithm:**
1. Draw $Y \sim g$, $U \sim \text{Unif}(0,1)$.
2. Accept $Y$ if $U \le \frac{f(Y)}{M g(Y)}$; else reject and repeat.

**Acceptance probability:** $P(\text{accept}) = 1/M$. The expected number of draws is $M$ — so you want $M$ close to 1 (tight envelope).

> **Example (sample a normal from Cauchy-like tails).** To sample from a distribution with heavy tails (e.g., a t-density) using a Cauchy envelope, compute the ratio; reject when the ratio is small. Higher-dimension generalizations become inefficient — a key reason MCMC exists.

**Bayesian view:** rejection sampling can sample from $p(\theta \mid \mathcal{D}) \propto p(\theta)p(\mathcal{D}\mid\theta)$ using the prior as envelope — but this fails badly when data is informative.

---

## 15.4 Importance Sampling

Estimates expectations without drawing from the target. To estimate $E_f[h(X)] = \int h(x)f(x)dx$, draw from a proposal $g$ and reweight:

$$E_f[h(X)] = E_g\left[h(X)\frac{f(X)}{g(X)}\right] \approx \frac{1}{n}\sum_{i=1}^n h(X_i)\, w_i, \qquad w_i = \frac{f(X_i)}{g(X_i)}$$

**Weights** $w_i$ = importance weights; normalization of weights yields the **self-normalized** estimate.

> **Example.** Estimate $P(X > 5)$ for $X \sim N(0,1)$ (rare event!). Proposal: $N(4,1)$ (concentrates mass near 5). Reweight with $w_i = \frac{\phi(x_i)}{\frac{1}{\sqrt{2\pi}}e^{-(x_i-4)^2/2}}$. The rare-event probability becomes a manageable weighted average — variance reduction through clever choice of $g$.

**Why it matters:** it's the foundation of particle filtering, and the "proposal–weight" pattern recurs throughout computational statistics.

---

## 15.5 Monte Carlo Methods

**Monte Carlo** = estimating quantities by simulating randomness and averaging.

$$\theta = E[f(X)] \approx \hat\theta_n = \frac{1}{n}\sum_{i=1}^n f(X_i), \qquad X_i \text{ i.i.d. from the model}$$

- **Unbiased:** $E[\hat\theta_n] = \theta$.
- **Converges** by the LLN; by the CLT, $\hat\theta_n \approx N(\theta, \sigma^2/n)$ where $\sigma^2 = \operatorname{Var}(f(X))$.
- **Error:** standard error $\approx \sigma/\sqrt{n}$ — 10× more samples give 10× more accuracy in variance, but only $\sqrt{10} \approx 3.16\times$ in standard error.

> **Example (Buffon's needle / $\pi$).** Throw $n$ points uniformly into $[-1,1]^2$; estimate $\pi \approx 4 \times \frac{\text{points in unit circle}}{n}$. With $n = 10^6$, error $\approx \frac{\sqrt{\pi(4-\pi)}}{\sqrt{n}}/4 \approx 0.001$.

> **Example (integral).** $\int_0^1 e^{-x^2}dx \approx \frac{1}{n}\sum e^{-U_i^2}$. No closed form needed.

**When Monte Carlo wins:** high-dimensional integrals (grid methods explode), complex dependencies, intractable normalizing constants.

---

## 15.6 Markov Chain Monte Carlo (MCMC)

**The problem:** in Bayesian inference you need $p(\theta \mid \mathcal{D}) \propto p(\theta)L(\theta)$, but the normalizing constant $Z = \int p(\theta)L(\theta)d\theta$ is intractable. Direct sampling (rejection/importance) collapses in high dimensions.

**MCMC idea:** build a Markov chain whose **stationary distribution is the target** $\pi$. Run the chain; after burn-in, samples are (approximately) from $\pi$. Then any expectation $E_\pi[f]$ is estimated by the chain average — justified by ergodicity (Module 11).

**Requirements:** irreducibility (can reach everywhere), aperiodicity, positive recurrence, and detailed balance (reversibility) suffices:
$$\pi(i)\, Q(i \to j) = \pi(j)\, Q(j \to i)$$

> **Example (Metropolis on a grid).** Target $\pi$ on $\{1,\ldots,n\}$, proposal = step ±1. Accept moves to raise probability, reject with appropriate probability to keep balance. Over time the histogram of visited states ≈ $\pi$.

---

## 15.7 Metropolis–Hastings Algorithm

The workhorse. Target $\pi$, proposal $q(y \mid x)$.

**Algorithm:**
1. Start at $x_0$.
2. For each step: propose $y \sim q(\cdot \mid x_t)$.
3. Compute acceptance ratio:
   $$\alpha(x_t, y) = \min\left(1, \frac{\pi(y)\, q(x_t \mid y)}{\pi(x_t)\, q(y \mid x_t)}\right)$$
4. With probability $\alpha$: $x_{t+1} = y$; else $x_{t+1} = x_t$.

**Why it works:** the chain has $\pi$ as its stationary distribution (detailed balance). Crucially, only the *ratio* $\pi(y)/\pi(x)$ appears — the intractable normalizing constant cancels!

**Tuning:** the proposal step size matters. Too big → low acceptance (chain sticks); too small → slow exploration. Rule of thumb: target acceptance ≈ 0.23 (high-d) / 0.44 (low-d).

> **Example (sampling a Beta posterior).** Target $\pi(\theta) \propto \theta^{a+k-1}(1-\theta)^{b+n-k-1}$. Proposal $\theta' \sim N(\theta, s^2)$ clipped to $(0,1)$. Accept with the ratio — the chain walks through the posterior, visiting states proportional to their probability.

---

## 15.8 Gibbs Sampling

Specialize MH when **full conditionals** $p(x_j \mid x_{\setminus j})$ are easy to sample. Update each coordinate in turn:

1. Initialize $x^{(0)}$.
2. For each sweep: for $j = 1..d$, sample
   $$x_j^{(t+1)} \sim p(x_j \mid x_1^{(t+1)}, \ldots, x_{j-1}^{(t+1)}, x_{j+1}^{(t)}, \ldots, x_d^{(t)})$$

Every step has acceptance probability 1 (the full conditional *is* the optimal proposal). After burn-in, samples come from the joint $\pi$.

> **Example (bivariate normal).** $p(x, y) = N((0,0), \Sigma)$. Full conditionals are normal:
> $x \mid y \sim N(\rho y, 1-\rho^2)$, $y \mid x \sim N(\rho x, 1-\rho^2)$. Iterate — the sampled pairs trace out the joint normal.
>
> **Bayesian use:** in a regression with prior on weights and variance, alternately sample weights given variance and variance given weights — both are conjugate and easy. This is how Gibbs powers hierarchical models, LDA, and mixed models.

---

## 15.9 Hamiltonian Monte Carlo (HMC)

HMC accelerates exploration using **gradient information**. Treat the target as an energy landscape; simulate a "particle" with momentum to glide through the space.

- Introduce auxiliary momentum $p \sim N(0, M)$; the joint is $e^{-H}$ with Hamiltonian $H(x,p) = -\log\pi(x) + \frac12 p^T M^{-1}p$.
- Use leapfrog integrator steps; then Metropolis-correct the discretization error.
- **Properties:** suppresses random-walk behavior, scales to high dimensions, fewer correlated samples.

**This is the algorithm behind Stan and modern Bayesian software** (with NUTS, the no-U-turn sampler, an adaptive variant).

> **Intuition:** instead of a random walk that lingers (like MH), HMC "rolls a ball" over the log-posterior — long jumps toward regions of high probability, with acceptance near 1.

---

## 15.10 Bootstrap Methods

**Bootstrap** = resample your data with replacement to quantify uncertainty without parametric assumptions.

- **Sample:** draw $B$ bootstrap samples of size $n$ (with replacement) from the data.
- **Recompute the statistic** $\hat\theta^*_b$ for each.
- **Standard error / CI:** from the spread of $\hat\theta^*_b$ (percentiles give a bootstrap confidence interval).

> **Example.** Median of a skewed dataset: sample median has unknown theory; bootstrap it. 10,000 resamples → histogram of medians → 95% percentile interval. No formula needed.
>
> **Why it works:** the empirical distribution is a consistent estimate of the true distribution (Glivenko–Cantelli), so resampling mimics the sampling process.

---

## 15.11 Variance Reduction Techniques

The Monte Carlo error is $\sigma/\sqrt{n}$; variance reduction is cheaper than more samples.

- **Antithetic variates:** pair samples $U$ and $1-U$ (negatively correlated) — halves variance for monotone $f$.
- **Control variates:** use a correlated, known-expectation variable $C$: estimate $\theta - b(C - E[C])$.
- **Stratified sampling:** partition the space, sample proportionally within each stratum — ensures coverage of rare regions.
- **Importance sampling:** draw where the integrand is large (§15.4).
- **Rao–Blackwellization:** replace estimators by their conditional expectation given a sufficient statistic (variance shrinks).

> **Example.** Estimating $\int_0^1 e^{x} dx \approx 1.718$: plain MC uses $e^{U}$ (variance ≈ 0.242); using the control variate $C = U$ with $E[C] = 1/2$ and $b \approx 1.72$ (its covariance ratio) cuts variance to ≈ 0.02 — a 10× reduction.

---

## 15.12 Probabilistic Programming

**Probabilistic programming languages (PPLs)** let you *declare* a model and automatically run inference:

- Model code: priors + likelihood (a generative program).
- Inference engine: picks the algorithm (MCMC/HMC, variational, message passing) and handles the plumbing.

**Examples:** Stan, PyMC, NumPyro, TensorFlow Probability, Anglican, Gen.

> **Example (PyMC-flavored).** A beta-binomial model: `theta ~ Beta(2, 2)`; `data ~ Binomial(n, theta)`. Run NUTS → posterior samples for $\theta$. The user writes the model, not the inference machinery.

**Advantages:** fast prototyping, correct-by-construction inference, reusable building blocks, GPU-vectorized sampling.

---

## 15.13 Randomized Algorithms

Algorithms whose correctness or running time is *probabilistic* — faster or simpler than deterministic alternatives:

- **Monte Carlo algorithms:** may err with bounded probability (e.g., Miller–Rabin primality test — composites claimed prime with prob < $4^{-k}$).
- **Las Vegas algorithms:** always correct, random time (e.g., randomized quicksort — worst-case avoided with high probability).

**Analysis toolkit (from Module 7):** union bound, Chernoff/Hoeffding bounds, martingale inequalities, random matrix results.

> **Example (Freivalds' matrix check).** To verify $AB = C$, pick random $v \in \{0,1\}^n$ and test $A(Bv) = Cv$ — $O(n^2)$ instead of $O(n^3)$. If $AB \ne C$, the test fails with probability ≥ 1/2; repeat 50 times → error < $2^{-50}$. This is how streaming verification works in practice.

---

## 15.14 Worked Problems

**Problem 1.** Sample $X \sim \text{Exp}(2)$ via inverse transform: $X = -\frac{1}{2}\ln(1-U)$. Verify: $P(X \le x) = P(-\frac12\ln(1-U) \le x) = P(U \le 1 - e^{-2x}) = 1 - e^{-2x}$. ✓

**Problem 2.** Monte Carlo estimate of $\int_0^1 \sqrt{x}\, dx = \frac23$: average $\sqrt{U_i}$ over $n$ draws; standard error $\sigma/\sqrt{n}$ with $\sigma^2 = \operatorname{Var}(\sqrt{U}) = \frac13 - \frac{4}{9} = \frac{1}{9}$.

**Problem 3.** Rejection sampling normal using Laplace proposal: work out $M$ such that $\phi(x) \le M g(x)$. For $\text{Laplace}(0,1)$, $M = \sqrt{2e/\pi} \approx 1.32$, acceptance ≈ 0.76.

**Problem 4.** Metropolis for $\pi(\theta) \propto \theta^3(1-\theta)^5$ (Beta(4,6)) with proposal $N(\theta, 0.05^2)$: the acceptance ratio is $\frac{\theta'^3(1-\theta')^5}{\theta^3(1-\theta)^5}$ — implement and verify the chain's histogram matches Beta(4,6).

**Problem 5.** Bootstrap CI for the mean of a small skewed sample $\{1,2,3,100\}$: resample 10,000 times; the 2.5%–97.5% percentile interval captures the uncertainty in the mean without assuming normality.

---

## 15.15 Common Beginner Mistakes

1. **Using inverse transform when $F^{-1}$ isn't available** — that's what rejection/Gibbs/HMC are for.
2. **Forgetting burn-in** — the first samples reflect the start, not $\pi$.
3. **Using correlated MCMC samples as if independent** — account for autocorrelation (effective sample size).
4. **Choosing a proposal badly** — acceptance too low or high both hurt; tune it.
5. **Using importance weights without normalization** when the target is unnormalized.
6. **Claiming "Monte Carlo error shrinks like $1/n$"** — it shrinks like $1/\sqrt{n}$; variance like $1/n$.

---

## 15.16 Key Takeaways

- Everything starts from uniform random numbers; inverse transform is the master recipe.
- Rejection sampling: envelope + accept/reject; importance sampling: reweight proposals.
- Monte Carlo: averages → expectations; error $\propto \sigma/\sqrt{n}$; great in high dimensions.
- MCMC: build a chain with the target as its stationary distribution; Metropolis–Hastings needs only ratios; Gibbs samples full conditionals; HMC uses gradients.
- Bootstrap: resample data to estimate uncertainty nonparametrically.
- Variance reduction: antithetic/control/stratified/importance — cheaper than more samples.
- Probabilistic programming automates modeling + inference.
- Randomized algorithms: bounded-error (Monte Carlo type) and always-correct (Las Vegas).

**Next:** Module 16 — Advanced professional topics and research frontiers.
