# Module 3: Conditional Probability and Independence

> **Big Picture:** Almost every interesting probability question involves updating a belief when *new information* arrives: "Given that the test is positive, what's the chance you're sick?" That "given that" is the keyword. This module builds the machinery of conditional probability, independence, and Bayes' theorem — the foundation of modern machine learning, medicine, and rational reasoning.

---

## 3.1 Conditional Probability

The **conditional probability** of $A$ given $B$ is the probability that $A$ happens, *knowing for sure that $B$ has happened*. We write $P(A \mid B)$ and read "probability of $A$ given $B$."

**Definition:**

$$\boxed{P(A \mid B) = \frac{P(A \cap B)}{P(B)}} \qquad \text{provided } P(B) > 0$$

**Why it makes sense:** Once you know $B$ happened, the sample space shrinks from $\Omega$ to $B$. Inside that smaller space, the event you want is $A \cap B$. Divide by $P(B)$ to renormalize the probabilities so they sum to 1.

> **Example 1.** Roll one fair die.
>
> - $A$ = "roll an even number", $B$ = "roll a number greater than 2".
> - $A \cap B$ = {4, 6}, so $P(A \cap B) = \frac{2}{6}$.
> - $P(B) = \frac{4}{6}$.
> - $P(A \mid B) = \frac{2/6}{4/6} = \frac{1}{2}$.
>
> *Intuition check:* among the outcomes {3,4,5,6}, exactly half are even. ✓

> **Example 2.** Two coins are flipped. Given that at least one is heads, what's the chance both are heads?
>
> - $\Omega = \{HH, HT, TH, TT\}$, each with prob $\frac14$.
> - $B$ = "at least one H" = {HH, HT, TH}, $P(B) = \frac34$.
> - $A$ = "both H" = {HH}, $A \cap B = {HH}$.
> - $P(A \mid B) = \frac{1/4}{3/4} = \frac{1}{3}$. **Not $\frac12$!** The space of "at least one heads" has 3 equally likely outcomes.
>
> *Classic trap:* people say $\frac12$ because "the other coin could be H or T" — but they forget the ordering makes TH distinct from HT.

---

## 3.2 The Multiplication Rule

Rearranging the definition:

$$\boxed{P(A \cap B) = P(A \mid B) \, P(B) = P(B \mid A) \, P(A)}$$

**Generalized (chain rule) for $n$ events:**

$$P(A_1 \cap A_2 \cap \cdots \cap A_n) = P(A_1)\,P(A_2 \mid A_1)\,P(A_3 \mid A_1\cap A_2)\cdots P(A_n \mid A_1\cap\cdots\cap A_{n-1})$$

> **Example.** Drawing 3 cards without replacement. $P(\text{3 hearts}) = \frac{13}{52} \cdot \frac{12}{51} \cdot \frac{11}{50} = \frac{1716}{132600} \approx 0.0129$.

---

## 3.3 Tree Diagrams

A **tree diagram** is a visual way to apply the multiplication rule to sequential experiments. Each branch carries a probability; multiply along a path to get the probability of that full path.

```
            Start
          /       \
       H 1/2     T 1/2
      /   \      /   \
   H 1/2 T 1/2 H 1/2 T 1/2
   HH   HT     TH    TT
   1/4  1/4   1/4   1/4
```

Each level's probabilities on branches from one node must sum to 1.

> **Example.** A factory: Machine A makes 60% of parts with 2% defective; Machine B makes 40% with 5% defective.
>
> - Path probability "Machine A and defective" = $0.6 \times 0.02 = 0.012$.
> - Trees make the *Law of Total Probability* (next) automatic: total defective = $0.6(0.02) + 0.4(0.05) = 0.032$.

---

## 3.4 Law of Total Probability

If $B_1, B_2, \ldots, B_k$ form a **partition** of $\Omega$ (mutually exclusive and exhaustive), then for any event $A$:

$$\boxed{P(A) = \sum_{i=1}^{k} P(A \mid B_i)\, P(B_i)}$$

Think: total probability of $A$ = weighted average of its conditional probabilities, weighted by how common each $B_i$ is.

> **Example.** A disease test: 1% of the population has disease ($B_1$), 99% healthy ($B_2$). The test is positive 99% of the time if sick, and 5% if healthy ("false positive"). What's the overall positive rate?
> $$P(\text{+}) = 0.99 \times 0.01 + 0.05 \times 0.99 = 0.0099 + 0.0495 = 0.0594$$
> So ~5.9% of the population tests positive even though only 1% is sick — almost all positives are false positives. That's the *false positive paradox* (§3.10).

---

## 3.5 Bayes' Theorem

Bayes' theorem flips a conditional probability: from $P(\text{evidence} \mid \text{cause})$ to $P(\text{cause} \mid \text{evidence})$.

$$\boxed{P(A \mid B) = \frac{P(B \mid A)\, P(A)}{P(B)}}$$

Using the Law of Total Probability to expand $P(B)$:

$$P(A \mid B) = \frac{P(B \mid A)\, P(A)}{P(B \mid A)\,P(A) + P(B \mid A^c)\, P(A^c)}$$

**Structure to memorize:**

$$\text{Posterior} = \frac{\text{Likelihood} \times \text{Prior}}{\text{Evidence}}$$

- **Prior** $P(A)$: your belief *before* seeing the data.
- **Likelihood** $P(B \mid A)$: probability of the data *given* the cause.
- **Posterior** $P(A \mid B)$: updated belief *after* seeing the data.

> **Example (the classic medical test).** 1% disease prevalence. Test: sensitivity = 0.99 (P(positive | sick)), false positive rate = 0.05 (P(positive | healthy)). You test positive. What's the chance you're actually sick?
>
> $$P(\text{sick} \mid \text{+}) = \frac{0.99 \times 0.01}{0.99 \times 0.01 + 0.05 \times 0.99} = \frac{0.0099}{0.0594} \approx 0.167$$
>
> **Only ≈ 17%!** Even with a 99%-accurate test, a positive result usually means you're healthy — because the disease is rare. This surprises almost everyone; it's the *false positive paradox*.

---

## 3.6 Prior and Posterior Probability

- **Prior:** probability *before* new evidence — either an informed guess, historical data, or a reasoned estimate.
- **Posterior:** probability *after* incorporating evidence via Bayes' theorem.

Every update applies Bayes once; repeated updating = sequentially reusing the posterior as the new prior. This is the engine of Bayesian statistics (Module 13).

> **Example.** The chance a coin is double-headed: prior $\frac{1}{1000}$. You flip it 5 times — all heads. Posterior:
> $$P(\text{rigged} \mid 5H) = \frac{1 \cdot 0.001}{1 \cdot 0.001 + (1/2)^5 \cdot 0.999} \approx 0.031$$
> One test of 5 heads raised belief from 0.1% to 3.1%. Ten heads would give ~50%. Evidence accumulates.

---

## 3.7 Independence

Events $A$ and $B$ are **independent** if knowledge of one gives *no* information about the other:

$$P(A \mid B) = P(A) \quad \text{or equivalently} \quad \boxed{P(A \cap B) = P(A)\,P(B)}$$

**Never use intuition alone — use the definition.** Independence is a mathematical property of the probability, not a statement about causation.

> **Example 1.** Roll two dice. $A$ = "first die is even", $B$ = "second die is even". $P(A)P(B) = \frac12 \cdot \frac12 = \frac14 = P(\text{both even})$. Independent. ✓
>
> **Example 2.** Roll one die. $A$ = "roll even", $B$ = "roll less than 3" = {1,2}. $P(A)P(B) = \frac12 \cdot \frac13 = \frac16$, but $P(A\cap B) = P(\{2\}) = \frac16$. Independent — even though they involve the *same* roll! Disjoint ≠ independent.
>
> **Example 3.** Disjoint events with positive probability are NEVER independent (if $A$ happens, $B$ can't): $P(A \cap B) = 0 \ne P(A)P(B) > 0$.

**Generalizing to $n$ events:**

- **Pairwise independence:** $P(A_i \cap A_j) = P(A_i)P(A_j)$ for every pair.
- **Mutual independence:** the product rule holds for *every* subset: $P(A_{i_1}\cap \cdots \cap A_{i_k}) = \prod P(A_{i_j})$.

**Important:** Pairwise independence does **not** imply mutual independence.

> **Counterexample (three events, pairwise but not mutual).** Toss two coins.
>
> - $A$ = "first coin H", $B$ = "second coin H", $C$ = "the two coins match".
> - $P(A\cap C) = P(\{HH\}) = \frac14 = P(A)P(C)$. Similarly $P(B\cap C) = \frac14$. And $P(A\cap B) = \frac14$. So pairwise independent.
> - But $P(A \cap B \cap C) = P(\{HH\}) = \frac14 \neq P(A)P(B)P(C) = \frac18$. **Not mutually independent.**

---

## 3.8 Conditional Independence

Events $A$ and $B$ are **conditionally independent given $C$** if, *inside the world where $C$ is known*, they are independent:

$$P(A \cap B \mid C) = P(A \mid C)\, P(B \mid C)$$

> **Trap:** Independence given $C$ does **not** imply unconditional independence, and vice versa. This is the heart of *Simpson's paradox* (§3.11) and of how graphical models (Module 14) encode beliefs.

> **Example.** $C$ = "coin is biased toward heads". Given $C$, two flips are independent. But unconditionally (mixing over fair/biased coins), flips become *dependent* — one head makes another head more likely because it hints the coin is biased. So: conditionally independent, but not independent unconditionally.

---

## 3.9 Diagnostic Testing

Medical/screening tests are the canonical application. Define:

- **Sensitivity** = $P(\text{test}+ \mid \text{disease})$ — how well the test finds real cases.
- **Specificity** = $P(\text{test}- \mid \text{no disease})$ — how well it avoids crying wolf.
- **False positive rate** = $1 - \text{specificity} = P(\text{test}+ \mid \text{no disease})$.
- **False negative rate** = $1 - \text{sensitivity} = P(\text{test}- \mid \text{disease})$.
- **Prevalence** = $P(\text{disease})$ (the prior).
- **Positive predictive value (PPV)** = $P(\text{disease} \mid \text{test}+)$ — the posterior that actually matters to a patient.
- **Negative predictive value (NPV)** = $P(\text{no disease} \mid \text{test}-)$.

Bayes' theorem connects them:

$$PPV = \frac{\text{prev} \times \text{sens}}{\text{prev} \times \text{sens} + (1 - \text{prev}) \times (1 - \text{spec})}$$

> **Example.** Sensitivity 95%, specificity 90%, prevalence 2%.
>
> $$PPV = \frac{0.02 \times 0.95}{0.02 \times 0.95 + 0.98 \times 0.10} = \frac{0.019}{0.117} \approx 0.162$$
>
> Only 16% of positive results are real cases. Conclusion: **a great test can still have low PPV when the condition is rare.**

---

## 3.10 The False Positive Paradox

The paradox: with rare conditions, *most positive test results are false positives*, even with a highly accurate test. The name "paradox" comes from how unintuitive this feels — but the math is simple: the test must be compared against how rare the disease is.

$$P(\text{false positive}) \text{ dominates } P(\text{true positive}) \iff (1-\text{prev})(1-\text{spec}) > \text{prev}\cdot\text{sens}$$

**Implication:** Never report "the test is 99% accurate" to a patient without stating the prevalence. Always report *posterior* probabilities.

---

## 3.11 Simpson's Paradox

**Simpson's paradox:** A trend that appears in several separate groups can *reverse* when the groups are combined. Cause: a lurking/confounding variable, or unequal group sizes.

> **Classic example.** Two drugs:

| | Drug A success | Drug A failure | Drug B success | Drug B failure |
|---|---|---|---|---|
| Mild cases | 81 | 9 | 234 | 36 |
| Severe cases | 192 | 108 | 55 | 45 |

> - Mild: A: 81/90 = 90% vs B: 234/270 ≈ 86.7% → A better.
> - Severe: A: 192/300 = 64% vs B: 55/100 = 55% → A better.
> - Combined: A: 273/390 = 70% vs B: 289/370 ≈ 78% → **B "looks" better!**
>
> Explanation: Drug A was tested on more severe cases (300 severe vs 90 mild), which drags down its overall average. Drug B was mostly tested on mild cases. The group structure hides the truth: **drug A is better in every severity class.**

**Lessons:**
- Always condition on the confounder (here, severity).
- Aggregated data can lie. This is a leading cause of "data science" errors.
- Mathematically: it's perfectly possible for $P(\text{success}\mid A, \text{mild}) > P(\text{success}\mid B, \text{mild})$ and $P(\text{success}\mid A, \text{severe}) > P(\text{success}\mid B, \text{severe})$ while $P(\text{success}\mid A) < P(\text{success}\mid B)$.

---

## 3.12 Reliability Systems

Conditional probability models how systems fail, using series and parallel structures. Assume components fail independently, each with reliability $r_i = P(\text{component } i \text{ works})$.

- **Series system** (all must work): works iff all components work.
  $$R = r_1 r_2 \cdots r_n$$
  Reliability *decreases* fast with $n$ — "chains are only as strong as their weakest link."

- **Parallel system** (any one works): fails iff all fail.
  $$R = 1 - (1-r_1)(1-r_2)\cdots(1-r_n)$$
  Redundancy *increases* reliability — "backup systems."

- **Mixed systems:** decompose into series/parallel blocks.

> **Example.** A laptop needs CPU and at least one of two redundant power supplies to work. CPU reliability 0.99, each supply 0.95.
>
> - Parallel supplies: $R = 1 - (0.05)(0.05) = 0.9975$.
> - Overall: $0.99 \times 0.9975 = 0.9875$.

> **Example (n out of k).** A server farm needs at least 3 of 4 machines, each 0.9 reliable.
> $$R = \binom{4}{3}0.9^3(0.1) + \binom{4}{4}0.9^4 = 4(0.0729)(0.1) + 0.6561 = 0.9477$$

---

## 3.13 Probability Updates (Sequential Learning)

Updating beliefs over time is just repeated Bayes:

$$\text{Prior}_0 \xrightarrow{\text{evidence } E_1} \text{Posterior}_1 = \text{Prior}_1 \xrightarrow{\text{evidence } E_2} \text{Posterior}_2 \to \cdots$$

**Independence of evidence given the hypothesis** is the standard assumption (Naive Bayes style): if evidence pieces are conditionally independent given the cause, then

$$P(H \mid E_1, \ldots, E_n) \propto P(H) \prod_{i=1}^n P(E_i \mid H)$$

> **Example.** A spam filter: a message has words "FREE" and "PRIZE". Given a spam email, "FREE" appears with prob 0.3; given a ham email, 0.05. Similarly "PRIZE": 0.2 in spam, 0.01 in ham. Prior spam rate 0.1.
>
> $$P(\text{spam} \mid E_1, E_2) \propto 0.1 \times 0.3 \times 0.2 = 0.006$$
> $$P(\text{ham} \mid E_1, E_2) \propto 0.9 \times 0.05 \times 0.01 = 0.00045$$
> $$P(\text{spam} \mid \ldots) = \frac{0.006}{0.006+0.00045} \approx 0.93$$
>
> Each word raised the spam probability; together they make it 93% likely spam.

---

## 3.14 Worked Problems

**Problem 1.** Urn: 3 red, 2 blue. Draw 2 without replacement. $P(\text{second is blue} \mid \text{first is red})$?
- After first red: 2 red, 2 blue left → $\frac{2}{4} = \frac12$.

**Problem 2.** Two factories, A and B. A produces 40% of goods, B 60%. Defect rates: A 5%, B 10%. A randomly chosen defective product: what's the probability it came from A?
- $P(A \mid D) = \frac{P(D\mid A)P(A)}{P(D)} = \frac{0.05 \times 0.40}{0.05 \times 0.40 + 0.10 \times 0.60} = \frac{0.02}{0.08} = 0.25$.

**Problem 3.** $P(A) = 0.5$, $P(B) = 0.4$, $P(A \cap B) = 0.2$.
- $P(A \mid B) = 0.2/0.4 = 0.5 = P(A)$ → independent! ✓
- $P(A \cup B) = 0.5 + 0.4 - 0.2 = 0.7$.

**Problem 4.** Monty Hall (famous). 3 doors, 1 car, 2 goats. You pick door 1. Monty (who knows where the car is) opens a goat door, then offers to switch.
- If you always switch, you win unless your initial pick had the car: $P(\text{win by switching}) = \frac23$.
- If you stay: $\frac13$.
- *Why:* conditioned on Monty's action, the remaining closed door carries the car with probability $\frac23$. (Work it out with Bayes; note Monty's strategy matters — he *must* reveal a goat and never reveal the car.)

**Problem 5.** Prove independence $\Rightarrow$ independence of complements:
- $P(A^c \cap B) = P(B) - P(A \cap B) = P(B) - P(A)P(B) = P(B)(1-P(A)) = P(A^c)P(B)$. ✓

---

## 3.15 Common Beginner Mistakes

1. **Confusing $P(A\mid B)$ with $P(B \mid A)$** — the prosecutor's fallacy. "Test positive given sick" ≠ "sick given test positive."
2. **Forgetting to divide by $P(B)$** — conditional probabilities must be renormalized.
3. **Calling disjoint events independent** — they're the opposite.
4. **Assuming independence** — verify $P(A\cap B) = P(A)P(B)$.
5. **Aggregating across groups** without checking for confounders (Simpson's paradox).
6. **Saying "it's 50/50" for mutually exclusive two-outcome problems** — outcomes may not be equally likely.

---

## 3.16 Key Takeaways

- $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$; conditional probability shrinks the sample space.
- Multiplication rule: $P(A\cap B) = P(A\mid B)P(B)$; chain rule extends to $n$ events.
- Law of total probability: $P(A) = \sum_i P(A\mid B_i)P(B_i)$ over any partition.
- Bayes' theorem: $\text{Posterior} \propto \text{Likelihood} \times \text{Prior}$.
- Independence: $P(A\cap B) = P(A)P(B)$; pairwise ≠ mutual; independent ≠ disjoint.
- Conditional independence is its own concept and does not imply (or follow from) unconditional independence.
- False positive paradox and Simpson's paradox are real-world traps — always condition properly.
- Reliability: series multiplies, parallel complements, $k$-of-$n$ uses the binomial formula.

**Next:** Module 4 — Random variables: turning outcomes into numbers.
