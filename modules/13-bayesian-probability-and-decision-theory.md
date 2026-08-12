# Module 13: Bayesian Probability and Decision Theory

> **Big Picture:** Module 3 gave you Bayes' theorem as a formula. This module treats it as a *philosophy and a workflow*: probability as rational degree of belief, updated by evidence. We meet priors, likelihoods, posteriors, conjugate families, prediction, and then the crucial bridge from *probability* to *action*: decision theory — expected utility, loss functions, risk, and optimal decisions. This is the mathematics behind modern machine learning and rational choice.

---

## 13.1 The Bayesian Workflow

The core loop:

$$\underbrace{P(\theta)}_{\text{prior}} \xrightarrow[\text{data } \mathcal{D}]{\text{Bayes}} \underbrace{P(\theta \mid \mathcal{D})}_{\text{posterior}} \propto \underbrace{P(\mathcal{D} \mid \theta)}_{\text{likelihood}} \cdot \underbrace{P(\theta)}_{\text{prior}}$$

1. Choose a **prior** for the unknown parameter $\theta$ (belief before data).
2. Write the **likelihood** $P(\mathcal{D} \mid \theta)$ (model of how data arises).
3. Multiply, normalize → **posterior** (belief after data).
4. Use the posterior for estimation, prediction, and decisions.

The normalization constant $\int P(\mathcal{D}\mid\theta)P(\theta)d\theta$ is the **marginal likelihood / evidence**.

---

## 13.2 Prior Probability

**Prior** $P(\theta)$ = belief about $\theta$ before seeing data.

**Types:**
- **Informative:** encodes strong domain knowledge (e.g., "past trials suggest success rate ≈ 0.7").
- **Weakly informative:** mild constraints (e.g., "success rate between 0 and 1, slightly favoring center").
- **Non-informative:** "let the data speak" — uniform, Jeffreys prior $p(\theta) \propto \sqrt{I(\theta)}$ (invariant under reparameterization), or improper priors ($\int p = \infty$, like $p(\theta) \propto 1$ on $\mathbb{R}$) used when they yield proper posteriors.

> **Example.** Estimating the fraction of clicks (CTR): prior $\theta \sim \text{Beta}(1, 1) = \text{Unif}(0,1)$ — non-informative. Or $\text{Beta}(5, 95)$ if you believe CTR ≈ 5%.

---

## 13.3 Likelihood

The **likelihood** $L(\theta) = P(\mathcal{D} \mid \theta)$ is the probability of the observed data *as a function of $\theta$*. Note: it's a function of $\theta$ (with data fixed), not a probability distribution in $\theta$ (it needn't integrate to 1).

For i.i.d. data $x_1, \ldots, x_n$: $L(\theta) = \prod_i f(x_i \mid \theta)$.

**Log-likelihood:** $\ell(\theta) = \sum_i \ln f(x_i \mid \theta)$ — maximized for MLE; the posterior mode (MAP) maximizes $\ell(\theta) + \ln p(\theta)$.

> **Example.** Coin flips, $x_i \in \{0,1\}$, $k$ heads in $n$ flips: $L(\theta) = \theta^k(1-\theta)^{n-k}$; $\hat\theta_{MLE} = k/n$.

---

## 13.4 Posterior Probability

By Bayes:
$$p(\theta \mid \mathcal{D}) = \frac{L(\theta)\,p(\theta)}{\int L(\theta')p(\theta')d\theta'}$$

**Posterior is a compromise** between prior and data. For large data, the likelihood dominates (prior washes out) — the *Bernstein–von Mises* idea: posterior ≈ normal around the MLE for large $n$.

> **Example (Beta–Binomial).** Prior $\theta \sim \text{Beta}(a, b)$, data $k$ heads in $n$ flips:
> $$p(\theta \mid k) \propto \theta^{k}(1-\theta)^{n-k} \cdot \theta^{a-1}(1-\theta)^{b-1} = \theta^{a+k-1}(1-\theta)^{b+n-k-1}$$
> ⇒ $\theta \mid k \sim \text{Beta}(a + k, b + n - k)$.
>
> With prior Beta(2,2) and data 8 heads in 10: posterior Beta(10, 4), posterior mean $= \frac{10}{14} \approx 0.71$ (between prior mean 0.5 and MLE 0.8 — pulled toward the prior).

---

## 13.5 Bayes' Rule in Full Generality

For continuous parameters and data:
$$p(\theta \mid x) = \frac{f(x\mid\theta)\,p(\theta)}{\int f(x\mid\theta)\,p(\theta)\,d\theta}$$

For hierarchical/compound models: apply the same identity level by level.

**Sequential updates:** posterior from round 1 becomes the prior for round 2:
$$p(\theta \mid x_1, x_2) \propto f(x_2 \mid \theta)\, \underbrace{f(x_1\mid\theta)p(\theta)}_{=p(\theta\mid x_1) \cdot c}$$
*Bayesian learning is just repeated multiplication.*

> **Example.** Same coin, round 1: 8/10 heads → Beta(10,4). Round 2: 15/20 heads → posterior Beta(25, 9). Notice it equals the one-shot posterior from 23/30 heads — order of updates doesn't matter.

---

## 13.6 Conjugate Priors

A prior family is **conjugate** if the posterior is in the same family. Conjugacy = closed-form Bayesian updates (no integration needed).

| Likelihood | Conjugate prior | Posterior |
|---|---|---|
| Bernoulli / Binomial | Beta($a,b$) | Beta($a+k, b+n-k$) |
| Poisson | Gamma($\alpha,\beta$) | Gamma($\alpha+\sum x_i, \beta+n$) |
| Normal (known $\sigma$) | Normal | Normal (precision adds) |
| Normal (known mean) | Inverse-Gamma | Inverse-Gamma |
| Multinomial | Dirichlet | Dirichlet |
| Exponential | Gamma | Gamma |

> **Example (Poisson–Gamma).** Calls/hour $x_i \sim \text{Poisson}(\lambda)$, prior $\lambda \sim \text{Gamma}(\alpha, \beta)$. With $\sum x_i$ calls over $n$ hours: posterior $\lambda \sim \text{Gamma}(\alpha + \sum x_i, \beta + n)$. If $\alpha = 2, \beta = 1$ (prior mean 2) and you observe 30 calls in 5 hours: posterior Gamma(32, 6), mean $\approx 5.33$.

---

## 13.7 Predictive Distributions

**Posterior predictive:** the distribution of a *new* observation $x_{\text{new}}$, averaging over the posterior uncertainty in $\theta$:

$$p(x_{\text{new}} \mid \mathcal{D}) = \int p(x_{\text{new}} \mid \theta)\, p(\theta \mid \mathcal{D})\, d\theta$$

*Why integrate?* If you plug in a single point estimate, you ignore parameter uncertainty. The predictive distribution is the honest forecast.

**Prior predictive:** same with the prior — useful for model checking ("does the prior make sense before seeing data?").

> **Example (Beta–Binomial).** $\theta \mid \mathcal{D} \sim \text{Beta}(a', b')$, $a' = a + k$, $b' = b + n - k$:
> $$P(\text{next flip is heads}) = E[\theta] = \frac{a'}{a' + b'}$$
> and $P(\text{next } m \text{ flips give } j \text{ heads})$ is Beta-Binomial:
> $$\frac{\binom{m}{j} B(a' + j, b' + m - j)}{B(a', b')}$$

---

## 13.8 Hierarchical Models

**Hierarchical models** share statistical strength across groups by putting a prior on the priors.

$$y_{ij} \sim N(\theta_j, \sigma^2), \qquad \theta_j \sim N(\mu, \tau^2), \qquad \mu \sim \text{flat}, \ \tau \sim \text{prior}$$

- Level 1: data within group $j$ around $\theta_j$.
- Level 2: group means $\theta_j$ around the overall mean $\mu$, with between-group variance $\tau^2$.
- **Partial pooling:** estimates shrink toward $\mu$ more when $\tau$ is small or group $n_j$ is small. Fully-pooled (all one group) ignores groups; no-pooling (each group separate) overfits; partial pooling is the sweet spot.

> **Example (classrooms).** Test scores across 20 schools, 10 students each. Rather than 20 separate estimates (unreliable for small schools), a hierarchical model borrows information: small schools' estimates get shrunk toward the overall average — this is the mathematical basis of "shrinkage" methods like empirical Bayes and James–Stein.

---

## 13.9 Bayes Factors

Model comparison via **Bayes factor**:

$$BF_{12} = \frac{P(\mathcal{D} \mid M_1)}{P(\mathcal{D} \mid M_2)} = \frac{\int P(\mathcal{D}\mid\theta_1, M_1)P(\theta_1\mid M_1)d\theta_1}{\int P(\mathcal{D}\mid\theta_2, M_2)P(\theta_2\mid M_2)d\theta_2}$$

**Posterior odds** = Prior odds × Bayes factor:
$$\frac{P(M_1 \mid \mathcal{D})}{P(M_2 \mid \mathcal{D})} = \frac{P(M_1)}{P(M_2)} \cdot BF_{12}$$

**Interpretation scale (Jeffreys):** $BF > 3$ substantial, $> 10$ strong, $> 100$ decisive (roughly, since $2\ln BF$ is on the deviance scale).

*Unlike $p$-values, Bayes factors weigh *evidence for* a model against another, and automatically penalize complexity (marginalizing over parameters integrates out irrelevant ones).*

> **Example.** A coin gives 8 heads in 10. Model 1: fair ($\theta = 0.5$). Model 2: $\theta \sim \text{Unif}(0,1)$. $P(\mathcal{D}\mid M_1) = (0.5)^{10} \approx 0.00098$. $P(\mathcal{D}\mid M_2) = \int_0^1 \theta^8(1-\theta)^2 d\theta = B(9,3) = \frac{1}{440} \approx 0.00227$. $BF = 0.00227/0.00098 \approx 2.32$ — only mild evidence for the flexible model, because it must spread probability over all $\theta$.

---

## 13.10 Bayesian Decision Theory

**Decision theory:** choose an action $a \in \mathcal{A}$ to minimize expected loss (or maximize expected utility), where the expectation is over your uncertainty (posterior).

**Elements:**
- **State of the world:** $\theta \sim p(\theta \mid \mathcal{D})$ (posterior).
- **Action:** $a$ (estimate, prediction, treatment choice, ad shown).
- **Loss:** $L(\theta, a)$ = cost of choosing $a$ when truth is $\theta$.

**Optimal Bayesian decision:**
$$a^* = \arg\min_a E[L(\theta, a)] = \arg\min_a \int L(\theta, a)\, p(\theta \mid \mathcal{D})\, d\theta$$

> **Example.** Estimate $\theta$ under squared error loss $L(\theta, a) = (\theta - a)^2$: optimum is the **posterior mean** $E[\theta \mid \mathcal{D}]$. Under absolute loss $|\theta - a|$: posterior **median**. Under 0–1 loss (correct/incorrect): posterior **mode** (MAP). *The loss function picks the estimator!*

---

## 13.11 Expected Utility

**Utility theory:** rank outcomes by utility $u(x)$, choose the action maximizing *expected utility*:

$$a^* = \arg\max_a E[u(\text{outcome}(a))]$$

**Von Neumann–Morgenstern theorem:** a rational agent (satisfying consistency axioms) must behave as if maximizing expected utility. This makes "expected utility" the normative standard for decisions under uncertainty.

- **Risk aversion:** $u$ concave ($u'' < 0$) → prefers sure thing to fair gamble. Measured by Arrow–Pratt coefficient $-u''/u'$.
- **Risk neutrality:** linear $u$.
- **Risk seeking:** convex $u$.

> **Example.** Choice A: \$100 guaranteed. Choice B: 50% chance of \$250, else \$0. If $u(x) = \ln x$: $E[u(A)] = \ln 100 \approx 4.605$; $E[u(B)] = 0.5\ln 250 \approx 2.76$. Choose A — risk aversion. With $u(x) = x$: $E = 100$ vs $125$, choose B.

---

## 13.12 Loss Functions

| Loss | Definition | Bayes-optimal action |
|---|---|---|
| Squared error | $(\theta - a)^2$ | Posterior mean |
| Absolute error | $|\theta - a|$ | Posterior median |
| 0–1 | $\mathbb{1}_{\theta \ne a}$ | Posterior mode (MAP) |
| Asymmetric/linear (LinEx) | $e^{c(a-\theta)} - c(a-\theta) - 1$ | Closed-form via MGF |
| Misclassification | $\sum_c L_{tc} p(c \mid x)$ | Minimum expected cost class |

> **Example (classification).** Spam classifier: false positive (mark good email as spam) costs 10, false negative costs 1. Predict "spam" iff $p(\text{spam}\mid x) \times 1 > p(\text{ham}\mid x) \times 10$, i.e., iff $p(\text{spam}\mid x) > 10/11 \approx 0.909$. Asymmetric losses shift decision thresholds.

---

## 13.13 Risk

**Risk** (frequentist sense): expected loss averaged over data under the true $\theta$:
$$R(\theta, \delta) = E_\theta[L(\theta, \delta(\mathcal{D}))]$$

- **Bayes risk:** average of $R$ over the prior: $r(\pi, \delta) = \int R(\theta,\delta)\, \pi(\theta)\, d\theta$.
- **Minimax estimator:** minimizes the worst-case risk: $\arg\min_\delta \max_\theta R(\theta, \delta)$.
- **Admissibility:** $\delta$ is inadmissible if some other estimator has $\le$ risk for all $\theta$ and $<$ for some. A classic example: the sample mean is inadmissible in dimension ≥ 3 under squared loss (James–Stein beats it everywhere).

> **Example.** Estimating a normal mean $\theta \sim N(0, \tau^2)$ with one observation $X$: posterior mean is $\delta(x) = \frac{\tau^2}{1 + \tau^2} x$ — it *shrinks* the MLE toward 0. This shrinkage estimator has smaller risk than $x$ itself. This is the seed of ridge regression, random effects, and James–Stein.

---

## 13.14 Credible Intervals

A **credible interval** (Bayesian) is a set $C$ with posterior probability $1 - \alpha$:

$$P(\theta \in C \mid \mathcal{D}) = 1 - \alpha$$

Two flavors:
- **Equal-tailed:** between the $\alpha/2$ and $1-\alpha/2$ posterior quantiles.
- **Highest posterior density (HPD):** the narrowest interval with the required mass — includes the most probable values.

> **Key contrast with frequentist CIs:** a 95% credible interval means "probability 0.95 that $\theta$ is in this interval, given my prior and data." A frequentist CI means "if I repeat sampling, 95% of intervals contain the true $\theta$." Different semantics, often similar numbers.

> **Example.** Posterior Beta(10,4): 95% equal-tailed interval ≈ (0.50, 0.88) — the plausible range of the success rate.

---

## 13.15 Bayesian vs Frequentist Thinking

| | Bayesian | Frequentist |
|---|---|---|
| Probability is | Degree of belief | Long-run frequency |
| Unknown $\theta$ | A random variable (prior → posterior) | A fixed constant |
| Uses | Prior + likelihood | Likelihood only |
| Output | Posterior distribution, credible intervals | Point estimate, confidence intervals, $p$-values |
| Strengths | Coherent updates, handles small data, prediction | Long-run guarantees, no prior subjectivity needed |
| Weaknesses | Prior choice matters | Confidence intervals often misinterpreted; $p$-values ≠ evidence |

**Reconciliation:** with vague priors and large data, Bayesian posteriors ≈ frequentist intervals (Bernstein–von Mises). Both are legitimate; professionals should know both and pick based on the question.

---

## 13.16 Probabilistic Machine Learning Basics

Bayesian thinking is baked into modern ML:

- **Generative models:** model $P(x, y)$ then classify via $P(y \mid x)$.
- **Naive Bayes classifier:** $P(y \mid x) \propto P(y)\prod_j P(x_j \mid y)$ — conditionally independent features; a simple but strong baseline (spam filtering!).
- **Bayesian linear regression:** prior $w \sim N(0, \tau^2 I)$, likelihood normal → posterior normal, predictions integrate over $w$ (exactly the predictive distribution machinery).
- **MAP vs MLE:** maximizing posterior (regularized likelihood) vs likelihood alone; regularization (ridge = Gaussian prior on weights) emerges from priors.
- **Posterior inference in practice:** exact for conjugates; otherwise MCMC / variational methods (Modules 14–15).

> **Example (Naive Bayes).** $p(\text{spam}) = 0.1$; word "FREE" appears in 30% of spam, 1% of ham. A message containing "FREE": $P(\text{spam}\mid\text{FREE}) \propto 0.1 \times 0.3 = 0.03$ vs $0.9 \times 0.01 = 0.009$ → spam probability ≈ 0.77.

---

## 13.17 Worked Problems

**Problem 1.** Coin: prior Beta(1,1); data 30 heads in 50. Posterior and 95% interval?
- Beta(31, 21); mean $= 31/52 \approx 0.596$.

**Problem 2.** Squared-error loss: show posterior mean minimizes $E[(\theta-a)^2]$.
- $\frac{d}{da}E[(\theta-a)^2] = E[-2(\theta-a)] = -2(E[\theta] - a) = 0 \Rightarrow a = E[\theta]$. ✓

**Problem 3.** Poisson–Gamma: prior Gamma(1, 1); observe 20 calls in 10 hours → posterior Gamma(21, 11), mean ≈ 1.91 calls/hour.

**Problem 4.** Decision: sell a product for \$100 profit if it works (prob 0.7) or fails (\$0). Alternative: test it for \$10, perfect info.
- Expected without test: $0.7 \times 100 = 70$. With test (perfect): $0.7 \times 100 + 0.3 \times 0 - 10 = 60$. Skip the test — value of information is \$0 here (70 > 60). (Value of information = how much expected utility increases; with imperfect tests, compute it via posterior.)

**Problem 5.** Bayes factor: data 5/10 heads; compare fair ($M_1$) vs $\text{Beta}(1,1)$ prior ($M_2$).
- $P(\mathcal{D}\mid M_1) = 0.5^{10}$. $P(\mathcal{D}\mid M_2) = B(6,6) = \frac{5!5!}{11!} \approx 0.00108$. $BF = 0.00108/0.00098 \approx 1.11$ — essentially no evidence either way.

---

## 13.18 Common Beginner Mistakes

1. **Treating the posterior as the likelihood** — you must multiply by the prior and normalize.
2. **Using point estimates for prediction** — predictive distributions integrate over uncertainty.
3. **Choosing a loss function carelessly** — the "best" estimate depends on your loss.
4. **Ignoring prior sensitivity** — check how the posterior changes with different priors.
5. **Confusing credible and confidence intervals** — different statements entirely.
6. **Believing "more data fixes a bad prior"** is automatic — true asymptotically, but the prior shapes small-sample results.

---

## 13.19 Key Takeaways

- Bayes: posterior ∝ likelihood × prior; sequential updating = repeated Bayes.
- Priors: informative / weakly informative / non-informative (Jeffreys, improper).
- Conjugate families give closed-form posteriors (Beta–Binomial, Poisson–Gamma, Normal–Normal, Dirichlet–Multinomial).
- Predictive distributions average over posterior uncertainty — the honest forecast.
- Hierarchical models + partial pooling = shrinkage.
- Bayes factors quantify model evidence; penalize complexity automatically.
- Decision theory: minimize expected posterior loss; loss function determines the estimator (mean / median / mode).
- Expected utility + risk aversion; minimax & admissibility (James–Stein).
- Credible intervals vs confidence intervals — know the difference.
- Bayesian thinking is the mathematical spine of modern probabilistic ML.

**Next:** Module 14 — Information theory, entropy, and probabilistic modeling.
