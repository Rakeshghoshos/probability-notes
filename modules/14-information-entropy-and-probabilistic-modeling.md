# Module 14: Information, Entropy, and Probabilistic Modeling

> **Big Picture:** "How much uncertainty is in a distribution?" "How different are two distributions?" "How much does one variable tell me about another?" These questions define **information theory**, invented by Claude Shannon in 1948. The tools — entropy, cross-entropy, KL divergence, mutual information — are now the lingua franca of machine learning (loss functions), statistics (model selection), and communications. This module then builds structured probabilistic models: exponential families, graphical models, HMMs, and Markov random fields.

---

## 14.1 Self-Information

The **information content** (surprise) of an outcome with probability $p$:

$$h(x) = -\log_2 p(x)$$

- Rare events carry more information (baseball anomaly "surprises" more than the usual outcome).
- **Base:** $\log_2$ → units of **bits**; $\ln$ → **nats**.

**Axiomatic requirements:** information is additive for independent events, decreases with probability, continuous. These force the log form. That's why a fair coin flip = 1 bit: $-\log_2(1/2) = 1$.

> **Example.** "It rained today" in a desert ($p = 0.01$): $-\log_2 0.01 \approx 6.64$ bits. In a rainforest ($p = 0.9$): 0.15 bits.

---

## 14.2 Entropy

The **entropy** is the expected surprise — the average number of bits to optimally encode outcomes from $p$:

$$\boxed{H(X) = H(p) = -\sum_x p(x)\log_2 p(x)}$$

**Properties:**
- $H \ge 0$; $H = 0$ iff $X$ is deterministic (no uncertainty).
- **Maximized by uniform:** $H \le \log_2 |\mathcal{X}|$, equality iff uniform.
- Additive for independent variables: $H(X,Y) = H(X) + H(Y)$.

> **Example.** Coin: $H = -\frac12\log\frac12 - \frac12\log\frac12 = 1$ bit. Biased $p = 0.9$: $H = -0.9\log_2 0.9 - 0.1\log_2 0.1 \approx 0.469$ bits — less uncertainty.
>
> **Interpretation:** the minimum average number of bits needed to encode outcomes (Shannon source coding theorem) is $H(X)$. A fair coin needs 1 bit; a 0.9-biased coin can be compressed to ~0.47 bits on average.

**Joint and conditional entropy:**
$$H(X, Y) = -\sum_{x,y} p(x,y)\log p(x,y), \qquad H(X \mid Y) = -\sum p(x,y)\log p(x \mid y)$$

**Chain rule:** $H(X, Y) = H(X) + H(Y \mid X)$.

**Continuous case (differential entropy):** $h(X) = -\int f(x)\log f(x)\, dx$ — *can be negative* (unlike discrete). Used for Gaussians: $h(N(\mu,\sigma^2)) = \frac12\ln(2\pi e\sigma^2)$.

---

## 14.3 Cross-Entropy

$$H(p, q) = -\sum_x p(x)\log q(x)$$

The average number of bits needed to encode data drawn from $p$ using the (possibly wrong) code/optimized model $q$.

**Facts:**
- $H(p,q) \ge H(p)$ with equality iff $q = p$ (Gibbs inequality).
- Cross-entropy = entropy + KL divergence: $H(p,q) = H(p) + D_{KL}(p \| q)$.

> **Why ML uses it:** training classifiers minimizes **cross-entropy loss** $-\frac{1}{n}\sum_i \log q(y_i \mid x_i)$ — exactly the empirical cross-entropy between the true labels and model probabilities. Minimizing it ≈ minimizing KL (since $H(p)$ is fixed).

---

## 14.4 KL Divergence (Relative Entropy)

$$\boxed{D_{KL}(p \,\|\, q) = \sum_x p(x)\log\frac{p(x)}{q(x)}}$$

**Interpretation:** the "extra cost" (in bits) of using $q$ to encode $p$-distributed data — a measure of how different $q$ is from $p$.

**Properties:**
- **Non-negativity:** $D_{KL}(p \| q) \ge 0$, equality iff $p = q$ (Gibbs / Jensen inequality).
- **Not symmetric:** $D_{KL}(p\|q) \ne D_{KL}(q\|p)$ in general — it's a *divergence*, not a distance.
- Not a metric (no symmetry, no triangle inequality).

> **Example.** $p$ = fair coin (0.5, 0.5), $q$ = biased (0.9, 0.1):
> $$D_{KL}(p\|q) = 0.5\log_2\frac{0.5}{0.9} + 0.5\log_2\frac{0.5}{0.1} \approx 0.510$$
> $$D_{KL}(q\|p) = 0.9\log_2\frac{0.9}{0.5} + 0.1\log_2\frac{0.1}{0.5} \approx 0.737$$
> Asymmetry is visible.

**Continuous:** $D_{KL}(p\|q) = \int p(x)\log\frac{p(x)}{q(x)}dx$. For two normals: $D_{KL}(N(\mu_1,\sigma_1^2)\|N(\mu_2,\sigma_2^2)) = \log\frac{\sigma_2}{\sigma_1} + \frac{\sigma_1^2 + (\mu_1-\mu_2)^2}{2\sigma_2^2} - \frac12$.

**Uses:** ELBO in variational inference, VAEs, model selection, information criteria.

---

## 14.5 Mutual Information

$$\boxed{I(X; Y) = D_{KL}(p(x,y) \,\|\, p(x)p(y)) = H(X) - H(X \mid Y)}$$

How much $Y$ reduces uncertainty about $X$ (symmetric).

**Equivalent forms:**
- $I(X;Y) = H(X) + H(Y) - H(X,Y)$.
- $I(X;Y) = \sum_{x,y} p(x,y)\log\frac{p(x,y)}{p(x)p(y)}$.

**Properties:**
- $I \ge 0$; $I = 0$ iff $X, Y$ **independent** — the *most general* dependence detector (catches any nonlinear relationship, unlike Pearson correlation).
- $I \le \min(H(X), H(Y))$.

**Conditional mutual information:** $I(X;Y \mid Z) = H(X\mid Z) - H(X\mid Y,Z)$.

> **Example.** $X$ = weather, $Y$ = umbrella use. If $Y$ perfectly predicts $X$, $I = H(X)$. If independent, $I = 0$. Mutual information generalizes correlation to arbitrary dependence.

**Data processing inequality:** if $X \to Y \to Z$ (Markov), then $I(X; Z) \le I(X; Y)$ — "processing can't create information."

---

## 14.6 Maximum Entropy Principle

Among all distributions consistent with known constraints, choose the one with **maximum entropy** — the "least presumptuous" distribution that respects the constraints.

| Constraints | Max-entropy distribution |
|---|---|
| None (support known) | Uniform |
| Known mean | Exponential |
| Known mean and variance | Normal |
| Known mean (non-negative) | Geometric (discrete) / Exponential (continuous) |

> **Example.** You know a process has mean 10 and variance 4 but nothing else → model it as $N(10, 4)$: it's the maximum-entropy choice, hence the "default" and the reason normals appear everywhere.

**Principle of minimum entropy:** on the Bayesian side, choose the *prior* closest to a reference distribution subject to constraints — connecting MaxEnt to Bayes and exponential families.

---

## 14.7 Exponential Families

A family of distributions with density

$$p(x \mid \theta) = h(x) \exp\{\theta^T T(x) - A(\theta)\}$$

- $\theta$: natural parameters.
- $T(x)$: sufficient statistics.
- $A(\theta)$: log-partition function (normalizer; $e^{A(\theta)} = \int h(x)e^{\theta^T T(x)}dx$).

**Members:** Bernoulli, Binomial, Poisson, Geometric, Exponential, Gamma, Beta, Normal, Multinomial — almost every distribution you've met. (Non-members: uniform on $[0,\theta]$, $t$-distribution, mixture distributions.)

**Beautiful facts:**
- $E[T(X)] = \nabla A(\theta)$; $\operatorname{Cov}(T(X)) = \nabla^2 A(\theta)$ — moments come from derivatives of $A$.
- **Conjugate priors exist in the same family** (the source of Module 13's conjugacy!).
- Maximum entropy distributions **are** exponential families (§14.6 — the constraints specify the sufficient statistics).
- MLE is consistent and efficient; the natural-gradient updates make them the workhorses of GLMs (logistic/Poisson/linear regression all live here).

> **Example (Bernoulli as exponential family).** $p(x\mid\theta) = \theta^x(1-\theta)^{1-x} = \exp\{x\ln\frac{\theta}{1-\theta} + \ln(1-\theta)\}$ with $T(x) = x$, $A(\theta) = -\ln(1-\theta) = \ln(1+e^{\theta_{nat}})$.

---

## 14.8 Probabilistic Graphical Models

**PGMs** encode joint distributions as graphs: nodes = variables, edges = dependence. The graph structure makes computation and reasoning tractable.

$$p(x_1, \ldots, x_n) = \prod_i p(x_i \mid \text{parents}(x_i)) \quad \text{(Bayesian networks)}$$

**Two big families:**
- **Bayesian networks (directed acyclic graphs):** edges have direction (cause → effect).
- **Markov random fields (undirected):** dependencies are symmetric.

**Key ideas:**
- **Factorization** vs **conditional independence** (Markov properties) are equivalent.
- **d-separation** (directed) / **graph separation** (undirected) read off conditional independencies from the graph.
- **Inference:** compute marginals $p(x_i \mid \text{evidence})$; exact (variable elimination, belief propagation) or approximate (sampling, variational).

> **Example (Naive Bayes as PGM).** $p(y, x_1, \ldots, x_d) = p(y)\prod_j p(x_j \mid y)$ — a star graph with $y$ at the center. The graph visually *is* the model.

---

## 14.9 Hidden Markov Models (HMMs)

A classic PGM for *sequential* data with unobserved state:

$$Y_1 \to Y_2 \to \cdots \to Y_T \qquad \text{(hidden states, Markov chain)}$$
$$\downarrow \quad \downarrow \quad \cdots \quad \downarrow$$
$$X_1 \quad X_2 \quad \cdots \quad X_T \qquad \text{(observations)}$$

- **Parameters:** initial $\pi$, transition $A$ (state $i \to j$), emission $B$ (state → observation).
- **Assumptions:** first-order Markov on states; observations conditionally independent given the current state.

**Three canonical problems (Baum–Welch / Rabiner):**
1. **Evaluation:** $P(X_{1:T} \mid \text{model})$ — forward algorithm.
2. **Decoding:** most likely state path — Viterbi algorithm (dynamic programming).
3. **Learning:** estimate $A, B, \pi$ — Baum–Welch (EM).

> **Example (speech/tagging).** States = part-of-speech (NOUN, VERB...), observations = words. Viterbi finds the most likely tag sequence: "I shot an elephant" → I/PRON shot/VERB an/DET elephant/NOUN. HMMs are also the backbone of gene-finding and old-school speech recognition.

**Forward algorithm** (evaluation): $\alpha_t(j) = P(X_1^t, Y_t = j) = e_j(X_t)\sum_i \alpha_{t-1}(i)A_{ij}$, answer $P(X_{1:T}) = \sum_j \alpha_T(j)$.

---

## 14.10 Markov Random Fields (MRFs)

**Undirected graphical models.** Joint density factorizes over **cliques** (fully-connected subgraphs) via **potentials**:

$$p(x) = \frac{1}{Z}\prod_{C \in \mathcal{C}} \psi_C(x_C), \qquad Z = \sum_x \prod_C \psi_C(x_C) \ \text{(partition function)}$$

**Hammersley–Clifford theorem:** the distribution factorizes over cliques **iff** it satisfies the *Markov property* (a variable is independent of everything else given its graph neighbors).

**Applications:** image denoising/segmentation (Ising model), spatial statistics, conditional random fields (CRFs) for structured prediction.

> **Example (Ising model).** Binary pixels $x_i \in \{\pm 1\}$ with $p(x) \propto \exp\left(\beta\sum_{i\sim j} x_i x_j + \sum_i h_i x_i\right)$ — neighboring pixels "like" to agree. The difficulty of computing $Z$ is why approximate inference (sampling) matters.

---

## 14.11 Information Theory in Probability and Statistics

- **Fano's inequality:** relates error probability to $H(X \mid Y)$: *"if $Y$ carries little information about $X$, you can't reliably predict $X$ from $Y$."* Gives lower bounds on error rates in classification/detection.
- **Shannon's noiseless coding theorem:** optimal code length ≈ $H(X)$.
- **Entropy-based model selection:** AIC/BIC (asymptotic approximations to cross-validation / marginal likelihood).
- **Principle of maximum entropy** ties to statistical mechanics and exponential families.

---

## 14.12 Probabilistic Reasoning (Beyond Model Classes)

**Probabilistic reasoning** = using a joint model to answer queries:

1. **Marginalization:** $p(x_i) = \sum_{\text{others}} p(\text{all})$.
2. **Conditioning (evidence):** $p(\text{query} \mid \text{evidence}) = \frac{p(\text{query},\text{evidence})}{p(\text{evidence})}$.
3. **Inference algorithms:** exact (variable elimination: factor-sums sequentially) or approximate (importance sampling, MCMC — Module 15; variational — ELBO).

**The curse of dimensionality:** a joint over $d$ binary variables has $2^d$ states; graphical structure + factorization makes reasoning feasible (this is *why* PGM factorization matters).

> **Example.** Alarm network: $p(A,B,E)$ with burglary $B$, earthquake $E$, alarm $A$: $p(b,e,a) = p(a|b,e)p(b)p(e)$. Evidence $A = \text{true}$ → compute $p(B \mid A)$ by summing over $E$ — a two-variable marginalization instead of an $8$-state brute force.

---

## 14.13 Worked Problems

**Problem 1.** Entropy of Bernoulli(0.25): $H = -0.25\log_2 0.25 - 0.75\log_2 0.75 \approx 0.811$ bits.

**Problem 2.** $X \sim \text{Bernoulli}(0.5)$, $Y = X \oplus W$ (XOR with independent noise $W \sim \text{Bernoulli}(0.1)$). Compute $I(X;Y)$.
- $H(X) = 1$. $H(X\mid Y)$: given $Y$, $X = Y \oplus W$ is still noisy → $H(X\mid Y) = H(W) = H(0.1) \approx 0.469$.
- $I(X;Y) = 1 - 0.469 = 0.531$ bits.

**Problem 3.** KL between $p = \text{Unif}$ on 4 values and $q = (0.5, 0.25, 0.125, 0.125)$:
- $D_{KL}(p\|q) = \sum \frac14 \log_2 \frac{1/4}{q} = \frac14[\log_2(0.5) + \log_2(1) + \log_2(2) + \log_2(2)] = \frac14[-1 + 0 + 1 + 1] = 0.25$ bits.

**Problem 4.** For $X \sim N(\mu, \sigma^2)$, differential entropy $= \frac12 \ln(2\pi e\sigma^2)$. Compare to discrete intuition: entropy grows with $\sigma^2$.

**Problem 5.** HMM forward pass sanity check: with $T = 1$ observation, $\alpha_1(j) = \pi_j e_j(x_1)$, and $P(x_1) = \sum_j \pi_j e_j(x_1)$ — the standard mixture marginal.

---

## 14.14 Common Beginner Mistakes

1. **Confusing entropy (uncertainty) with probability** — entropy is *expected* log-probability.
2. **Using KL as a metric** — it's asymmetric; use symmetric alternatives (Jensen–Shannon) if you need a distance.
3. **Thinking mutual information requires linearity** — it detects any dependence.
4. **Forgetting cross-entropy ≥ entropy** — minimizing cross-entropy loss is sound because of this.
5. **Ignoring the partition function $Z$ in MRFs** — it's usually intractable; that's the whole difficulty.
6. **Assuming all distributions are exponential families** — uniform on bounded interval, $t$, and mixtures are not.

---

## 14.15 Key Takeaways

- Self-information $-\log p$; entropy $H = E[-\log p]$ = bits needed to encode.
- Cross-entropy $H(p,q)$ and KL $D_{KL}(p\|q) = H(p,q) - H(p) \ge 0$.
- Mutual information $I(X;Y) = H(X) - H(X\mid Y)$; zero iff independent.
- Max-entropy principle: uniform / exponential / normal emerge from constraints.
- Exponential families: $h(x)e^{\theta^T T(x) - A(\theta)}$; moments via derivatives of $A$; conjugacy and GLMs.
- Graphical models: directed (Bayes nets) & undirected (MRFs); factorization ⇔ conditional independence.
- HMMs: forward / Viterbi / Baum–Welch; MRFs: clique potentials + partition function.
- Probabilistic reasoning = marginalize, condition, and infer — tractability from structure.

**Next:** Module 15 — Computational probability: simulation and Monte Carlo.
