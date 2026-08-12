# Module 11: Discrete-Time Stochastic Processes

> **Big Picture:** A **stochastic process** is a collection of random variables evolving over time — "$X_0, X_1, X_2, \ldots$". Real-world systems (stock prices, queues, weather, disease spread) are all processes. In discrete time we study the big three: **random walks**, **Markov chains**, and **martingales**. Martingales are the deepest idea: they formalize "fair games" and power the theory of gambling, finance, and optional stopping.

---

## 11.1 Stochastic Processes and Filtrations

**Process:** $X = \{X_n : n = 0, 1, 2, \ldots\}$, each $X_n$ a random variable.

**Filtration:** an increasing family of $\sigma$-algebras
$$\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \mathcal{F}_2 \subseteq \cdots$$
where $\mathcal{F}_n$ represents *all information available by time $n$*. Typically $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$.

**Adapted process:** $X_n$ is $\mathcal{F}_n$-measurable — its value is known by time $n$. "No peeking into the future."

> **Example.** $X_n$ = bankroll after $n$ coin flips. $\mathcal{F}_n$ = the results of the first $n$ flips. $X_n$ is adapted; the *next* result is not in $\mathcal{F}_n$.

---

## 11.2 Stopping Times

A **stopping time** $T$ is a random time with the property:
$$\{T \le n\} \in \mathcal{F}_n \quad \forall n$$

*"Whether to stop by time $n$ depends only on information available at time $n$."* You can't use future information to decide when to stop.

> **Examples:** "Stop after your first win" ✓; "Stop at the first time the price hits 2× the starting value" ✓; "Stop when the market crashes next month" ✗ (looks into the future).

**Famous abuse:** a *stopping rule* is fine, but a *stopping time* must be $\mathcal{F}_n$-decidable. Gamblers' "systems" that appear to beat fair games are usually secretly cheating this rule — the Optional Stopping Theorem (below) explains why they fail.

---

## 11.3 Random Walks

The simplest process: $S_n = S_0 + \sum_{i=1}^n \varepsilon_i$, with i.i.d. steps $\varepsilon_i$ (e.g., ±1 with prob 1/2 each).

- $E[S_n] = S_0 + n\mu$.
- $\operatorname{Var}(S_n) = n\sigma^2$.
- By the CLT, $S_n/\sqrt{n}$ is asymptotically normal.

**Key quantities:**
- **Return time** to origin: the walk is *recurrent* if it returns a.s. (1-D and 2-D simple random walks), *transient* if not (3-D and higher).
- **Hitting times** and **range** (number of distinct positions).

> **Example (1-D).** Start at 0, step ±1. Returns to 0 infinitely often a.s. (recurrence); expected return time is infinite! The walk keeps coming back but the gaps are long.

---

## 11.4 Gambler's Ruin

A gambler with capital $a$ plays a game with win probability $p$, bet of 1 each round; quits when broke or reaches $b > a$ (total capital $b$).

$$P(\text{reach } b \text{ before ruin}) = \begin{cases} \frac{1 - (q/p)^a}{1 - (q/p)^b} & p \neq 1/2 \\[4pt] \frac{a}{b} & p = 1/2 \end{cases} \qquad q = 1 - p$$

**Expected duration:** finite but grows quickly as $p \to 1/2$.

> **Example.** Start with \$10, target \$20, fair coin: $P(\text{success}) = 10/20 = 0.5$. With a tiny edge $p = 0.51$: $\frac{1-(0.49/0.51)^{10}}{1-(0.49/0.51)^{20}} \approx \frac{1-0.6776}{1-0.4592} = 0.596$. The edge compounds over many bets.

**Lesson:** against a fair game, you'll eventually go broke a.s. (bounded capital + infinite play). Casinos win because $p < 1/2$ plus they cap your upside ($b$).

---

## 11.5 Markov Chains

A **Markov chain** is a process with the **Markov property**:
$$P(X_{n+1} = j \mid X_0, \ldots, X_n) = P(X_{n+1} = j \mid X_n)$$

*The future depends on the past only through the present.* Memory of everything before is irrelevant.

**Transition matrix** $P$ (row-stochastic):
$$P_{ij} = P(X_{n+1} = j \mid X_n = i), \qquad \sum_j P_{ij} = 1$$

**State space:** finite or countable. Every row sums to 1.

> **Example (weather).** States {Sunny, Rainy}:
> $$P = \begin{pmatrix} 0.7 & 0.3 \\ 0.4 & 0.6 \end{pmatrix}$$
> If today is sunny, tomorrow: 70% sunny, 30% rainy. If today rainy: 40% sunny, 60% rainy.

---

## 11.6 Chapman–Kolmogorov Equations

The $n$-step transition probabilities satisfy:

$$P^{n+m}_{ij} = \sum_k P^n_{ik} P^m_{kj} \quad \Longleftrightarrow \quad P^{n+m} = P^n P^m$$

*The $n$-step transition matrix is the $n$-th power of $P$.*

> **Example (weather, above).** Probability it's rainy in 2 days given sunny today:
> $$P^2_{SR} = P_{SS}P_{SR} + P_{SR}P_{RR} = 0.7(0.3) + 0.3(0.6) = 0.39$$

---

## 11.7 Classification of States

- **Reachable:** $j$ reachable from $i$ if $P^n_{ij} > 0$ for some $n$.
- **Communicating:** $i \leftrightarrow j$ if mutually reachable. This is an equivalence relation; its classes are **communicating classes**.
- **Irreducible:** all states communicate (single class).
- **Closed:** a class you can't leave.

**Periodicity:**
- $d(i)$ = gcd of return times. If $d = 1$: **aperiodic**; if $d > 1$: **periodic** (e.g., a 2-state alternating chain has period 2).

> **Example.** States 0,1 with $P_{01} = P_{10} = 1$: period 2 (deterministic flip). States with self-loops: aperiodic.

---

## 11.8 Recurrence and Transience

- **Recurrent state:** return with probability 1. Then returns occur infinitely often.
- **Transient state:** positive chance of never returning. Then visits are finite.
- For irreducible chains, all states share the same character.

**Null vs positive recurrence:**
- **Positive recurrent:** expected return time finite → has a stationary distribution.
- **Null recurrent:** returns a.s. but expected return time infinite.

> **Example.** Simple random walk on $\mathbb{Z}$: recurrent (null recurrent). On $\mathbb{Z}^3$: transient. Random walk on a finite irreducible chain: always positive recurrent.

---

## 11.9 Absorbing States and Hitting Times

- **Absorbing state:** $P_{ii} = 1$ — once entered, never left.
- **Hitting time:** $T_j = \inf\{n \ge 1 : X_n = j\}$ — first visit time.
- Hitting probabilities solve linear equations:
  $$h_i = P(T_j < \infty \mid X_0 = i), \qquad h_i = \sum_k P_{ik} h_k, \quad h_j = 1$$

> **Example (gambler's ruin as Markov chain).** States 0..$b$; 0 and $b$ absorbing. Solving the hitting equations recovers §11.4.

---

## 11.10 Stationary Distributions

A distribution $\pi$ is **stationary** (invariant) if
$$\pi P = \pi \qquad \text{i.e.} \quad \pi_j = \sum_i \pi_i P_{ij} \ \forall j$$

*If you start with $\pi$, you stay in $\pi$ forever.*

**Fundamental theorem:** if a chain is irreducible and positive recurrent, it has a **unique** stationary distribution, given by
$$\pi_i = \frac{1}{E_i[T_i]} \qquad (\text{expected return time})$$

> **Example (2-state weather).** Solve $\pi = \pi P$:
> $$\pi_S = 0.7\pi_S + 0.4\pi_R, \quad \pi_R = 0.3\pi_S + 0.6\pi_R, \quad \pi_S + \pi_R = 1 \Rightarrow \pi = (4/7, 3/7)$$
> In the long run it rains $3/7 \approx 43\%$ of days.

---

## 11.11 Ergodicity

A chain is **ergodic** if it's irreducible, aperiodic, and positive recurrent. Then:
1. $\pi$ exists and is unique.
2. **Long-run time averages = space averages:**
   $$\frac{1}{n}\sum_{k=1}^{n} \mathbb{1}_{X_k = i} \to \pi_i \quad \text{a.s.}$$
   and more generally $\frac{1}{n}\sum_{k=1}^n g(X_k) \to \sum_i g(i)\pi_i$ a.s.
3. **Convergence to stationarity:** $P^n_{ij} \to \pi_j$ as $n \to \infty$ (total-variation convergence).

*"The chain forgets its start and settles into $\pi$."* This is the theoretical guarantee behind MCMC (Module 15).

> **Example (weather).** $P^n \to \begin{pmatrix} 4/7 & 3/7 \\ 4/7 & 3/7 \end{pmatrix}$ — each row becomes $\pi$.

---

## 11.12 Mixing

**Mixing** measures *how fast* the chain forgets its past. For ergodic chains, define total-variation distance:
$$\|P^n_{i\cdot} - \pi\|_{TV} = \frac12 \sum_j |P^n_{ij} - \pi_j|$$

**Mixing time:** $t_{\text{mix}}(\varepsilon) = \min\{n : \max_i \|P^n_{i\cdot} - \pi\|_{TV} \le \varepsilon\}$ — the number of steps until close to stationary *for any starting state*.

- **Convergence rate** is governed by the second-largest eigenvalue magnitude of $P$: $|\lambda_2| < 1$ for ergodic chains.
- Rapid mixing (small $t_{\text{mix}}$) matters for MCMC: if mixing is too slow, your samples aren't from $\pi$.

> **Example.** Random walk on a graph: mixing time relates to conductance (probability of crossing cuts). "Good mixing" = the chain explores the state space quickly.

---

## 11.13 Martingales

A process $(M_n)$ adapted to $\mathcal{F}_n$ is a **martingale** if:
1. $E[|M_n|] < \infty$,
2. $E[M_{n+1} \mid \mathcal{F}_n] = M_n$ a.s.

*Interpretation: the future, given the present, has the same expectation as the present — a fair game where your best forecast of tomorrow is today.*

**Submartingale:** $E[M_{n+1} \mid \mathcal{F}_n] \ge M_n$ (favorable game, drift up).
**Supermartingale:** $E[M_{n+1} \mid \mathcal{F}_n] \le M_n$ (unfavorable, drift down).

> **Example 1 (random walk).** $M_n = \sum_{i=1}^n \varepsilon_i$ with fair ±1 steps: $E[M_{n+1} \mid \mathcal{F}_n] = M_n + E[\varepsilon_{n+1}] = M_n$. Martingale. ✓
>
> **Example 2 (gambling).** Bankroll of a fair game = martingale. With a house edge = supermartingale (expected to shrink).
>
> **Example 3 (Doob).** If $X$ is any integrable RV, $M_n = E[X \mid \mathcal{F}_n]$ is a martingale — "your best forecast gets refined but stays centered."
>
> **Example 4 (product martingale).** If $Y_i$ i.i.d., mean 1, then $M_n = \prod_{i=1}^n Y_i$ is a martingale: $E[M_{n+1} \mid \mathcal{F}_n] = M_n E[Y_{n+1}] = M_n$. Used heavily in branching processes and likelihood ratios.

---

## 11.14 Optional Stopping Theorem (OST)

The cleanest form: if $M$ is a martingale, $T$ a stopping time, and (say) $T$ is bounded (or $E[T] < \infty$ plus bounded increments), then

$$E[M_T] = E[M_0]$$

*You can't improve a fair game by stopping.* Stopping doesn't change the expectation.

> **Example (the double-down trap).** Martingale betting: double after each loss. Bankroll stays a martingale *until* you hit a bounded stop. With unlimited capital and no stop: $E[\text{bankroll at stopping}] = E[\text{initial}]$, so the "system" makes no expected profit — the gambler's fallacy in action.
>
> **Gambler's ruin via OST:** $M_n$ = bankroll (fair game), $T$ = time you reach 0 or $b$. $E[M_T] = M_0$ gives $0 \cdot P(\text{ruin}) + b \cdot P(\text{win}) = a$, so $P(\text{win}) = a/b$. ✓ (Matches §11.4.)

---

## 11.15 Doob Inequalities

Control the *maximum* of a martingale in terms of its terminal value.

**Doob's maximal inequality:** for a non-negative submartingale and $p \ge 1$:
$$P\left(\max_{0 \le k \le n} M_k \ge \lambda\right) \le \frac{E[M_n]}{\lambda} \quad \text{(for } p = 1, \text{ nonneg.)}$$

**$L^p$ maximal inequality ($p > 1$):**
$$E\left[\max_{0\le k \le n} |M_k|^p\right] \le \left(\frac{p}{p-1}\right)^p E[|M_n|^p]$$

> **Why it matters:** martingale convergence and the "martingale CLT" for processes rest on these; they're the probabilistic analogue of the inequality $|\text{max}| \le (\text{sum})$.

---

## 11.16 Martingale Convergence Theorem

If $M_n$ is a martingale bounded in $L^1$ (i.e., $\sup_n E[|M_n|] < \infty$), then

$$M_n \xrightarrow{a.s.} M_\infty \quad \text{for some integrable } M_\infty$$

If $\sup_n E[M_n^2] < \infty$ (an $L^2$-bounded martingale), convergence is also in $L^2$.

**Classic interpretation:** even a fair game can *converge* — the wealth $M_n$ settles down rather than oscillating forever.

> **Example (Doob martingale).** $M_n = E[X \mid \mathcal{F}_n]$ with $E[|X|] < \infty$: converges a.s. to $E[X \mid \mathcal{F}_\infty]$. This is Lévy's theorem — the honest justification of "Bayesian learning" and the basis of the martingale CLT and filtering.

---

## 11.17 Doob Decomposition

Every integrable submartingale $X$ decomposes uniquely as:

$$X_n = M_n + A_n$$

- $M$: a martingale,
- $A$: an **increasing predictable** process with $A_0 = 0$ (the "drift" — known one step ahead).

> **Example.** $X_n$ = wins in a game with drift per round $d_n$ (known from $\mathcal{F}_{n-1}$). $A_n = \sum_{k\le n} d_k$, $M_n = X_n - A_n$. Removing the drift leaves a martingale.
>
> **Significance:** it decomposes a process into "fair randomness" ($M$) + "deterministic drift" ($A$). This is the discrete-time ancestor of the semimartingale decomposition in Itô calculus (Module 12).

---

## 11.18 Branching Processes (Galton–Watson)

**Setup:** start with one individual; each individual independently produces $K$ offspring with PGF $G(s) = E[s^K]$. Let $Z_n$ = population at generation $n$.

$$Z_n = \sum_{i=1}^{Z_{n-1}} K_i, \qquad G_{Z_n}(s) = G^{\circ n}(s) \ (\text{n-fold iterate})$$

**Mean:** $E[Z_n] = \mu^n$ where $\mu = E[K]$.
**Variance:** grows like $\sigma^2 \mu^{n-1} \frac{\mu^n - 1}{\mu - 1}$.

**Extinction probability** = smallest non-negative root of $s = G(s)$:

- If $\mu \le 1$: extinction with probability 1.
- If $\mu > 1$: extinction probability $\rho < 1$ (the subcritical, critical, supercritical trichotomy).

> **Example.** $K \sim \text{Poisson}(2)$ (supercritical, $\mu = 2$). Solve $s = e^{2(s-1)}$: $s = 0$ is a root; the other root is $\approx 0.203$. Extinction probability ≈ 20%. With $\mu \le 1$, extinction is certain — this is why pandemics or product-launch viral loops die out unless each case reproduces >1 on average.

---

## 11.19 Urn Models (Polya's Urn)

Start with $a$ red, $b$ blue. Draw a ball, then return it *plus one more of the same color*. Let $X_n$ = fraction of red after $n$ draws.

- $(X_n)$ is a **martingale** ($E[X_{n+1} \mid \mathcal{F}_n] = X_n$).
- It converges a.s. to a random limit $X_\infty \sim \text{Beta}(a, b)$.
- **Rich-get-richer:** early draws create lasting advantage — the model of preferential attachment (webs, reputations), success-breeds-success.

> **Insight:** the limit is random (unlike LLN situations) because the urn's composition is never "reset" — the initial symmetry is permanently broken.

---

## 11.20 Exchangeability and de Finetti's Theorem

A sequence $X_1, X_2, \ldots$ is **exchangeable** if its joint distribution is invariant under finite permutations:
$$(X_1, \ldots, X_n) \stackrel{d}{=} (X_{\pi(1)}, \ldots, X_{\pi(n)}) \quad \forall n, \pi$$

**de Finetti's theorem:** an infinite exchangeable binary sequence is *conditionally i.i.d.* given a latent mixing parameter $\Theta$:
$$P(X_1 = x_1, \ldots, X_n = x_n) = \int_0^1 \prod_{i=1}^n \theta^{x_i}(1-\theta)^{1-x_i}\, dF(\theta)$$

*Exchangeability ≠ independence, but it's "independence plus an unknown $\theta$."* This is the mathematical justification for treating an unknown success rate as random (a Bayesian prior) — a foundational bridge between frequentist and Bayesian thinking (Module 13).

> **Example.** Pólya urn's indicators are exchangeable (the order of draws doesn't matter for joint probabilities) but not independent — conditional on $\theta$, they are i.i.d. Bernoulli($\theta$), with $\theta \sim \text{Beta}(a, b)$.

---

## 11.21 Worked Problems

**Problem 1.** Markov chain with
$$P = \begin{pmatrix} 0.9 & 0.1 \\ 0.2 & 0.8 \end{pmatrix}.$$
Find the stationary distribution and the probability of state 1 in the long run.
- $\pi_0 = 0.9\pi_0 + 0.2\pi_1$, $\pi_0 + \pi_1 = 1$ ⇒ $\pi = (2/3, 1/3)$. Long-run: 1/3 of the time in state 1.

**Problem 2.** Show $M_n = S_n^2 - n$ is a martingale for a symmetric ±1 random walk.
- $E[S_{n+1}^2 - (n+1) \mid \mathcal{F}_n] = E[(S_n + \varepsilon_{n+1})^2 \mid \mathcal{F}_n] - n - 1 = S_n^2 + E[\varepsilon^2] - n - 1 = S_n^2 - n$. ✓

**Problem 3.** Gambler's ruin, $a = 5$, $b = 15$, $p = 1/2$: $P(\text{reach } 15) = 5/15 = 1/3$.

**Problem 4.** Branching with $K \sim \text{Bernoulli}(0.6)$ offspring: mean 0.6 ≤ 1 ⇒ extinction certain.

**Problem 5.** Optional stopping on the random walk: $E[\text{time to hit } \pm 2] = 4$ (using $M_n = S_n^2 - n$ stopped).

---

## 11.22 Common Beginner Mistakes

1. **Confusing $\mathcal{F}_n$-measurable with "knows the future"** — adapted means only past/present.
2. **Calling any fair-looking game a martingale** — verify $E[M_{n+1} \mid \mathcal{F}_n] = M_n$ with *conditioning*, not just $E$.
3. **Using OST without checking conditions** — unbounded stopping times break it (double-down).
4. **Thinking stationary distribution = limit from every start** — need ergodicity (aperiodicity) too.
5. **Using $P^n = (P_{ij})^n$ elementwise** — it's matrix power, not per-entry power.
6. **Assuming exchangeable = independent** — de Finetti says: conditionally i.i.d., not independent.

---

## 11.23 Key Takeaways

- Process = sequence of RVs; filtration = information flow; adapted = no peeking.
- Stopping times decide based only on the present/past.
- Random walks: recurrent in 1–2D, transient in 3D+; gambler's ruin solves exit probabilities.
- Markov chains: Markov property, transition matrices, Chapman–Kolmogorov, classification (irreducible/aperiodic/recurrent), stationary distribution $\pi P = \pi$, ergodicity, mixing times.
- Martingales: fair games; submartingales drift up, supermartingales down.
- OST: stopping can't beat a martingale. Doob inequalities bound maxima.
- Martingale convergence: bounded in $L^1$ ⇒ converges a.s.
- Doob decomposition: drift + martingale.
- Branching processes: mean < 1 ⇒ extinction; Pólya urn: martingale + random limit.
- de Finetti: exchangeable = conditionally i.i.d. — the Bayesian bridge.

**Next:** Module 12 — Continuous-time processes: Poisson, Brownian motion, and Itô calculus.
