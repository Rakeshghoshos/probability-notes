# Module 1: Foundations of Probability

> **Big Picture:** Probability is the mathematics of uncertainty. It tells you *how likely* something is to happen. Before you can flip a coin, roll a die, or model the stock market, you need the language and rules that all of probability is built on. This module is that language.

---

## 1.1 What is Probability?

**Probability** is a number between 0 and 1 that measures how likely an event is to occur.

- **0** means the event *never* happens (impossible).
- **1** means the event *always* happens (certain).
- **0.5** means the event happens *half the time*.
- Values in between reflect partial likelihood.

**Conventions:**

- Written as $P(\text{event})$ or $P(A)$.
- Can be written as a decimal ($0.25$), a fraction ($\frac{1}{4}$), or a percentage ($25\%$). They're all the same thing.

> **Example.** The probability of rolling a 6 on a fair die is $\frac{1}{6} \approx 0.1667 \approx 16.67\%$. The probability the sun rises tomorrow is (essentially) 1. The probability you roll a 7 with one die is 0.

---

## 1.2 Random Experiments

A **random experiment** is any process that:

1. Can be repeated (at least in principle),
2. Has a well-defined set of possible outcomes,
3. The outcome is not known in advance — it's uncertain.

**Examples:**

- Flipping a coin.
- Rolling a die.
- Drawing a card from a shuffled deck.
- Measuring the time until the next bus arrives.
- Checking tomorrow's weather.

Notice: you don't know the result ahead of time, but you *do* know the list of possible results. That list is the sample space.

---

## 1.3 Outcomes

An **outcome** is a single possible result of a random experiment. Each run of the experiment produces exactly one outcome.

**Examples:**

- Flipping a coin → outcomes: Heads (H), Tails (T).
- Rolling a die → outcomes: 1, 2, 3, 4, 5, 6.
- Rolling two dice → outcomes are ordered pairs like $(1,1), (1,2), \ldots, (6,6)$.

---

## 1.4 Sample Space

The **sample space**, written $\Omega$ (capital Greek "omega"), is the *set of all possible outcomes* of a random experiment.

**Examples:**

- Coin flip: $\Omega = \{H, T\}$
- One die: $\Omega = \{1, 2, 3, 4, 5, 6\}$
- Two dice: $\Omega = \{(1,1), (1,2), \ldots, (6,6)\}$ — 36 outcomes.
- A "spin the wheel where you can land anywhere on a circle": $\Omega$ is infinite (all real angles between $0$ and $360^\circ$).

> **Key fact for beginners:** The total probability of *all* outcomes together is always 1. Something must happen.

---

## 1.5 Events

An **event** is a subset of the sample space — a collection of outcomes you care about. We usually denote events with capital letters: $A$, $B$, $C$.

- **Simple event:** a single outcome (e.g., "roll a 3").
- **Compound event:** two or more outcomes (e.g., "roll an even number" = $\{2,4,6\}$).

**Examples (rolling one die, $\Omega = \{1,2,3,4,5,6\}$):**

- $A$ = "roll an even number" = $\{2, 4, 6\}$
- $B$ = "roll a number bigger than 4" = $\{5, 6\}$
- $C$ = "roll a 3" = $\{3\}$

The **probability of an event** $P(A)$ is the chance that the outcome lands *inside* that set. Since outcomes are mutually exclusive and cover everything, you can think of it as "adding up the probabilities of the outcomes in $A$."

> **Example.** For a fair die, $P(\text{even}) = P(\{2,4,6\}) = \frac{1}{6} + \frac{1}{6} + \frac{1}{6} = \frac{1}{2}$.

---

## 1.6 Classical Probability (Equally Likely Outcomes)

When every outcome in a *finite* sample space is equally likely, the classical definition applies:

$$P(A) = \frac{\text{number of outcomes in } A}{\text{total number of outcomes}} = \frac{|A|}{|\Omega|}$$

> **Example 1.** A fair die: $P(\text{even}) = \frac{3}{6} = \frac{1}{2}$.
>
> **Example 2.** Drawing one card from a 52-card deck: $P(\text{ace}) = \frac{4}{52} = \frac{1}{13}$.
>
> **Example 3.** Two coins: $\Omega = \{HH, HT, TH, TT\}$, so $P(\text{at least one head}) = \frac{3}{4}$.

> **Warning:** Classical probability only works when outcomes are equally likely. You cannot say "the chance of winning the lottery is 1/2 because you either win or you don't" — those two outcomes are not equally likely!

---

## 1.7 Three Interpretations of Probability

There are three main ways people interpret what a probability *means*.

### (a) Classical / Logical interpretation
Probability follows from symmetry and counting. A fair die has 6 symmetric faces, so each face gets $\frac{1}{6}$. No repeated experiments needed.

### (b) Frequentist interpretation
Probability is the *long-run relative frequency*. If you repeat the experiment $n$ times and the event happens $n_A$ times, then:

$$P(A) = \lim_{n \to \infty} \frac{n_A}{n}$$

In practice you never reach infinity, but with many trials the fraction stabilizes.

> **Example.** Flip a coin 10,000 times. You'll get close to 5,000 heads. The frequentist says: the probability of heads *is* this long-run frequency.

### (c) Bayesian / subjective interpretation
Probability is a *degree of belief* — how confident *you* are, updated by evidence. Different people can legitimately have different probabilities for the same event.

> **Example.** "The probability that this drug works" — before trials, a scientist might say 50%; after good trial data, 90%. It's not a repeatable experiment; it's a belief updated with evidence.

**For most of this course, we use the mathematical axioms that all three interpretations share.** The rules of probability (next section) are the same no matter which interpretation you prefer.

---

## 1.8 The Axioms of Probability (Kolmogorov's Axioms)

In 1933, Andrey Kolmogorov laid down three rules that *any* probability function must satisfy. Everything else in probability is derived from these.

Let $\Omega$ be the sample space and $P$ assign a number to each event.

1. **Non-negativity:** For every event $A$,
   $$P(A) \geq 0$$
2. **Normalization:** The whole sample space has probability 1,
   $$P(\Omega) = 1$$
3. **Countable additivity:** If $A_1, A_2, A_3, \ldots$ are pairwise disjoint events (no two overlap), then
   $$P(A_1 \cup A_2 \cup A_3 \cup \cdots) = \sum_{i=1}^{\infty} P(A_i)$$

These three axioms are enough to prove *every* rule below.

> **Why countable additivity matters:** It's the bridge from finite to infinite. For a fair die, $P(\Omega) = P(\{1\}\cup\{2\}\cup\cdots\cup\{6\}) = 6 \cdot \frac{1}{6} = 1$. For infinite spaces (e.g., "how many coin flips until heads?"), this axiom is what makes sums over infinitely many events well-defined.

---

## 1.9 The Complement Rule

The **complement** of an event $A$, written $A^c$, is "everything that is *not* $A$."

$$\boxed{P(A^c) = 1 - P(A)}$$

> **Why?** $A$ and $A^c$ are disjoint and together cover $\Omega$, so $P(A) + P(A^c) = P(\Omega) = 1$.

**Why it's useful:** Sometimes it's easier to compute the probability of "not happening" than "happening."

> **Example.** In a group of 30 people, what is the probability that at least two share a birthday? (This is the Birthday Problem, Module 2.) Directly counting "at least two" is messy. Instead compute the complement: "all 30 have distinct birthdays." The answer ends up ≈ 0.706 for "at least two share," so its complement ≈ 0.294.

---

## 1.10 Mutually Exclusive Events

Two events $A$ and $B$ are **mutually exclusive** (disjoint) if they cannot both happen at the same time: they share no outcomes, $A \cap B = \emptyset$.

> **Example.** Rolling one die: $A$ = "roll a 1", $B$ = "roll a 6". You can't roll both. Mutually exclusive.
>
> **Non-example:** $A$ = "roll an even number", $B$ = "roll a 6". Both can happen together — not mutually exclusive.

**For mutually exclusive events, the addition rule is simple:**

$$P(A \cup B) = P(A) + P(B)$$

---

## 1.11 The Addition Rule (General)

For *any* two events $A$ and $B$:

$$\boxed{P(A \cup B) = P(A) + P(B) - P(A \cap B)}$$

The $-$ subtracts the overlap so you don't count the common outcomes twice. If $A$ and $B$ are mutually exclusive, $P(A \cap B) = 0$, giving the simpler version above.

> **Example.** From a 52-card deck, draw one card.
>
> - $A$ = "the card is a heart" → $P(A) = 13/52$
> - $B$ = "the card is a face card (J, Q, K)" → $P(B) = 12/52$
> - $A \cap B$ = "heart face card" → $P(A \cap B) = 3/52$
>
> $$P(\text{heart or face card}) = \frac{13}{52} + \frac{12}{52} - \frac{3}{52} = \frac{22}{52} = \frac{11}{26}$$

---

## 1.12 Exhaustive Events

A collection of events is **exhaustive** if together they cover the whole sample space — at least one of them *must* happen.

$$A_1 \cup A_2 \cup \cdots \cup A_n = \Omega$$

**Example:** For one die, the events $\{\text{even}\}$ and $\{\text{odd}\}$ are exhaustive (and also mutually exclusive). So are $\{\leq 2\}, \{3,4\}, \{5,6\}$.

- If events are exhaustive and mutually exclusive, they form a **partition** of $\Omega$, and their probabilities sum to 1:
  $$P(A_1) + P(A_2) + \cdots + P(A_n) = 1$$
- Partitions are the workhorse behind the *Law of Total Probability* (Module 3).

---

## 1.13 Venn Diagrams

A **Venn diagram** is a picture of events as regions. The sample space $\Omega$ is a rectangle; events are circles/ovals inside it.

```
        ┌─────────────────────────┐
        │    Ω (sample space)     │
        │     ┌────┐              │
        │     │ A  │   ┌───┐      │
        │     │    │   │ B │      │
        │     └────┘   └───┘      │
        └─────────────────────────┘
```

- **Inside circle $A$** = outcomes in $A$.
- **Overlap** = $A \cap B$ (outcomes in both).
- **Union** $A \cup B$ = all shaded area in either circle.
- **Complement** $A^c$ = everything outside circle $A$.

Venn diagrams turn set operations into pictures, which makes the addition rule and De Morgan's laws intuitive.

**De Morgan's Laws** (worth memorizing):

$$(A \cup B)^c = A^c \cap B^c \qquad (A \cap B)^c = A^c \cup B^c$$

> **In words:** "Not (A or B)" means "not A and not B." "Not (both A and B)" means "not A or not B." These become crucial in Module 3 (diagnostic testing, system reliability).

---

## 1.14 Odds

**Odds** are an alternative way to express chance, especially common in gambling and medicine.

- **Odds in favor** of event $A$:
  $$\text{Odds}(A) = \frac{P(A)}{1 - P(A)} = \frac{P(A)}{P(A^c)}$$
- Often written as a ratio: odds $a:b$ means $P(A) = \frac{a}{a+b}$.

> **Example 1.** A horse wins with probability $\frac{1}{4}$. Odds in favor = $\frac{1/4}{3/4} = \frac{1}{3}$, written "1:3 against" or "3:1 against" depending on convention.

> **Example 2.** Bookmakers quote "2:1 against" meaning they think the chance is $\frac{1}{3}$. Betting odds and probabilities convert as:
> $$P(A) = \frac{\text{odds in favor}}{1 + \text{odds in favor}}$$

**Why it matters:** In medicine, "odds" appear in *odds ratios* (Module 13). In gambling, odds convert directly to payouts.

---

## 1.15 Equally Likely Outcomes

An outcome set is **equally likely** when each outcome has the same probability. This is the assumption that powers classical probability and most of Module 2.

- If there are $n$ equally likely outcomes, each has probability $\frac{1}{n}$.
- $P(A) = \frac{|A|}{n}$.

**Where it comes from:** symmetry (a fair die), design (a fair lottery), or convenience (a reasonable model). Be careful — assuming equally likely when it isn't true is a classic mistake.

> **Example.** Pick a random day of the week. If uniform (equal), $P(\text{weekend}) = \frac{2}{7}$.
>
> **Trap:** "It either rains or it doesn't, so $P(\text{rain}) = 1/2$." Wrong — those outcomes are not equally likely.

---

## 1.16 The Language of Sets — Quick Reference

| Term | Symbol | Meaning |
|---|---|---|
| Sample space | $\Omega$ | Set of all possible outcomes |
| Outcome | $\omega$ | A single possible result |
| Event | $A$ | A subset of $\Omega$ |
| Complement | $A^c$ | Not $A$ |
| Union | $A \cup B$ | $A$ or $B$ (or both) |
| Intersection | $A \cap B$ | $A$ and $B$ |
| Empty set | $\emptyset$ | The impossible event |
| Subset | $A \subseteq B$ | Every outcome of $A$ is in $B$ |
| Disjoint | $A \cap B = \emptyset$ | Mutually exclusive |

---

## 1.17 Worked Examples (Do these yourself)

**Example A.** Roll two fair dice. What is $P(\text{sum} = 7)$?
- $\Omega$ has $36$ equally likely outcomes.
- Pairs summing to 7: $(1,6),(2,5),(3,4),(4,3),(5,2),(6,1)$ — 6 outcomes.
- $P(\text{sum}=7) = \frac{6}{36} = \frac{1}{6}$.

**Example B.** A fair coin is flipped 3 times. Find $P(\text{at least two heads})$.
- $\Omega$ has $8$ equally likely outcomes.
- Favorable: HHH, HHT, HTH, THH → 4 outcomes.
- $P = \frac{4}{8} = \frac{1}{2}$.
- *Check with complement:* not(at least two heads) = at most one head = TTT, TTH, THT, HTT → 4 outcomes, so $1 - \frac{4}{8} = \frac{1}{2}$. ✓

**Example C.** $P(A) = 0.4$, $P(B) = 0.5$, $P(A \cap B) = 0.1$. Find $P(A \cup B)$.
- $P(A \cup B) = 0.4 + 0.5 - 0.1 = 0.8$.

**Example D.** The probability it rains is 0.3, and the probability the power goes out is 0.05 (independently of rain). Find $P(\text{rain or blackout})$.
- Assuming independence (Module 3): $P(\text{both}) = 0.3 \times 0.05 = 0.015$.
- $P(\text{rain or blackout}) = 0.3 + 0.05 - 0.015 = 0.335$.

---

## 1.18 Common Beginner Mistakes

1. **Assuming equally likely without justification** ("win or lose ⇒ 50%").
2. **Adding probabilities of events that overlap** (forgetting the $-$ $P(A\cap B)$ term).
3. **Believing complement is $A \cap B^c$** — no, $A^c$ is everything not in $A$.
4. **Thinking probability must be a fraction** — decimals and percents are fine, just keep them in $[0,1]$.
5. **Forgetting $P(\Omega) = 1$** — the single most useful sanity check.

---

## 1.19 Key Takeaways

- Probability is a number in $[0,1]$ measuring likelihood.
- Every experiment has a sample space; events are subsets of it.
- Classical probability = favorable outcomes / total outcomes, *only when equally likely*.
- Three interpretations: classical, frequentist, Bayesian (subjective). All share the same math.
- Kolmogorov's 3 axioms ($\geq 0$, total 1, countable additivity) generate all the rules.
- Addition rule: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- Complement rule: $P(A^c) = 1 - P(A)$.
- Use Venn diagrams to visualize; use odds when the problem mentions them.

**Next:** Module 2 — Counting and Combinatorics, where we learn to count outcomes systematically.
