# Module 2: Counting and Combinatorics

> **Big Picture:** Probability often reduces to counting: "how many favorable outcomes?" and "how many total outcomes?" This module gives you a toolbox of counting methods. Master these and half of probability problems become arithmetic.

---

## 2.1 The Fundamental Counting Principle (Multiplication Principle)

If a process has $n_1$ ways to do step 1, $n_2$ ways to do step 2, ..., $n_k$ ways to do step $k$ (and choices are independent), then the total number of outcomes is:

$$\boxed{n_1 \times n_2 \times \cdots \times n_k}$$

> **Example 1.** A restaurant has 4 appetizers, 7 mains, and 3 desserts. Number of full meals = $4 \times 7 \times 3 = 84$.

> **Example 2.** A password is 2 letters followed by 3 digits. Number of passwords (letters/digits reusable) = $26 \times 26 \times 10 \times 10 \times 10 = 676{,}000$.

> **Example 3.** Coin flipped 10 times → $2^{10} = 1024$ possible sequences of heads/tails.

**Watch out:** This counts *ordered* results and allows whatever repetition the problem allows.

---

## 2.2 Sampling: With or Without Replacement, Ordered or Not

The four fundamental sampling situations drive almost everything in this module.

| | Ordered (sequence) | Unordered (set) |
|---|---|---|
| **With replacement** | $n^k$ | $\binom{n+k-1}{k}$ (stars & bars) |
| **Without replacement** | $\frac{n!}{(n-k)!} = {}_nP_k$ | $\binom{n}{k}$ |

**Example setup:** choose $k$ items from a pool of $n$ distinct items.

- **Ordered, with replacement:** e.g., lock combinations, passwords. Count = $n^k$.
- **Ordered, without replacement:** e.g., first/second/third place medals. Count = $n(n-1)\cdots(n-k+1)$.
- **Unordered, without replacement:** e.g., a hand of cards. Count = $\binom{n}{k}$.
- **Unordered, with replacement:** e.g., choosing 3 flavors where repeats allowed. Count = $\binom{n+k-1}{k}$.

Keep this table as your compass.

---

## 2.3 Permutations (Ordered, Without Repetition)

A **permutation** is an arrangement of objects where **order matters**.

- **Permutation of all $n$ objects:** $n! = n \times (n-1) \times \cdots \times 1$.
- **Permutation of $k$ objects chosen from $n$:**

$${}_nP_k = \frac{n!}{(n-k)!} = n(n-1)\cdots(n-k+1)$$

> **Example 1.** 5 people in a line: $5! = 120$ orderings.

> **Example 2.** First, second, third place among 10 runners: ${}_{10}P_3 = 10 \times 9 \times 8 = 720$.

> **Example 3.** Number of distinct orderings of the letters of "MATH": $4! = 24$.

**Permutations with repeated items:** If some items are identical, divide out the duplicates. The number of distinct arrangements of $n$ items where item type $i$ appears $n_i$ times (with $n_1+\cdots+n_r = n$) is:

$$\frac{n!}{n_1!\, n_2! \cdots n_r!}$$

> **Example.** Letters of "MISSISSIPPI": M×1, I×4, S×4, P×2 → $\frac{11!}{1!\,4!\,4!\,2!} = 34{,}650$ distinct arrangements.

---

## 2.4 Combinations (Unordered, Without Repetition)

A **combination** is a selection where **order does not matter**. Choosing $k$ items from $n$ distinct items:

$$\binom{n}{k} = \frac{n!}{k!(n-k)!}$$

Read as "$n$ choose $k$." Also written $C(n,k)$ or ${}_nC_k$.

> **Example 1.** A 5-card poker hand from 52 cards: $\binom{52}{5} = 2{,}598{,}960$.

> **Example 2.** Choosing 3 members for a committee from 10 people: $\binom{10}{3} = 120$.

> **Example 3.** The number of distinct subsets of size $k$ of an $n$-element set.

**Key identities:**

- $\binom{n}{k} = \binom{n}{n-k}$ (choosing who's in = choosing who's out).
- $\binom{n}{0} = \binom{n}{n} = 1$.
- **Pascal's rule:** $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$.

---

## 2.5 Binomial Coefficients

The number $\binom{n}{k}$ is called a **binomial coefficient** because it appears in the binomial expansion:

$$(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k}$$

> **Example.** $(x+y)^3 = x^3 + 3x^2 y + 3x y^2 + y^3$. Coefficients are $\binom{3}{0}, \binom{3}{1}, \binom{3}{2}, \binom{3}{3} = 1,3,3,1$.

These coefficients count the number of sequences with exactly $k$ successes in $n$ trials — the engine behind the binomial distribution (Module 4).

**Pascal's triangle:** rows of binomial coefficients, each entry the sum of the two above.

```
      1
     1 1
    1 2 1
   1 3 3 1
  1 4 6 4 1
```

**Sum identity:** $\sum_{k=0}^n \binom{n}{k} = 2^n$ (number of all subsets of an $n$-element set).

---

## 2.6 Multinomial Coefficients

If you partition $n$ distinct objects into $r$ labeled groups of sizes $n_1, \ldots, n_r$, the number of ways is:

$$\frac{n!}{n_1! \, n_2! \cdots n_r!}$$

This is also the coefficient of $x_1^{n_1} x_2^{n_2} \cdots x_r^{n_r}$ in $(x_1 + x_2 + \cdots + x_r)^n$.

> **Example.** Deal 13 cards each to 4 bridge players: $\frac{52!}{13!\,13!\,13!\,13!} \approx 5.36 \times 10^{28}$.

> **Example.** Number of arrangements of A,A,A,B,B,C: $\frac{6!}{3!\,2!\,1!} = 60$.

---

## 2.7 Stars and Bars (Unordered, With Replacement)

Distribute $k$ identical objects into $n$ distinct bins. Count:

$$\binom{k + n - 1}{n - 1} = \binom{k+n-1}{k}$$

**Idea:** Represent $k$ objects as $k$ stars `*` and $n$ bins as $n-1$ bars `|`. Any arrangement of stars and bars is a valid distribution.

> **Example 1.** 5 identical cookies into 3 jars: $\binom{5+3-1}{3-1} = \binom{7}{2} = 21$ ways.
>
> E.g., `**|***|` = 2 cookies in jar 1, 3 in jar 2, 0 in jar 3.

> **Example 2.** Number of solutions to $x_1 + x_2 + x_3 + x_4 = 10$ with $x_i \geq 0$ integers: $\binom{10+4-1}{4-1} = \binom{13}{3} = 286$.

> **Example 3.** Solutions with $x_i \geq 1$: first give each bin 1, then distribute the remaining $k-n$: $\binom{k-1}{n-1}$. For $x_1+x_2+x_3 = 8$, $x_i \geq 1$: $\binom{7}{2} = 21$.

---

## 2.8 The Inclusion–Exclusion Principle

To count elements in a union of sets, add sizes, subtract overlaps, add back triple overlaps, etc.:

**Two sets:**
$$|A \cup B| = |A| + |B| - |A \cap B|$$

**Three sets:**
$$|A \cup B \cup C| = |A| + |B| + |C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|$$

**General (n sets):** alternate signs, with $(-1)^{k+1}$ in front of each $k$-way intersection sum.

> **Example.** In a class of 30: 18 play football, 15 play basketball, 10 play both. How many play at least one? $18 + 15 - 10 = 23$. How many play neither? $30 - 23 = 7$.

---

## 2.9 Derangements

A **derangement** is a permutation in which *no element stays in its original position*. The number of derangements of $n$ items is:

$$D_n = n! \sum_{k=0}^{n} \frac{(-1)^k}{k!}$$

**Values:** $D_1 = 0$, $D_2 = 1$, $D_3 = 2$, $D_4 = 9$, $D_5 = 44$.

> **Example.** 5 people each bring a hat; hats are returned randomly. The probability *no one* gets their own hat is $\frac{D_5}{5!} = \frac{44}{120} \approx 0.367$. Notice $D_n/n! \to e^{-1} \approx 0.3679$ as $n \to \infty$.

> **Example (small).** Arrange the letters 1,2,3 so no number is in its natural slot: only 231 and 312 → $D_3 = 2$.

---

## 2.10 Occupancy Problems

Count the ways to put $k$ balls into $n$ boxes. The answer depends on whether balls/boxes are distinguishable:

| Balls | Boxes | Count |
|---|---|---|
| Distinct | Distinct | $n^k$ |
| Identical | Distinct | $\binom{k+n-1}{n-1}$ (stars & bars) |
| Distinct | Identical | Stirling number $\left\{ {k \atop m} \right\}$ summed over $m$ |
| Identical | Identical | partition number $p(k)$ |

> **Example.** 3 distinct balls into 2 distinct boxes: $2^3 = 8$ placements.
>
> 3 identical balls into 2 distinct boxes: $\binom{3+2-1}{2-1} = 4$ ways (0+3, 1+2, 2+1, 3+0).

---

## 2.11 The Birthday Problem

In a room of $n$ people, what's the probability that at least two share a birthday (ignoring Feb 29, assuming 365 equally likely days)?

**Complement trick:** compute $P(\text{all distinct})$:

$$P(\text{all distinct}) = \frac{365}{365} \cdot \frac{364}{365} \cdot \frac{363}{365} \cdots \frac{365 - n + 1}{365}$$

$$P(\text{at least two share}) = 1 - \frac{{}_{365}P_n}{365^n}$$

| $n$ | 10 | 20 | 23 | 30 | 50 | 70 |
|---|---|---|---|---|---|---|
| $P$ | 0.117 | 0.411 | **0.507** | 0.706 | 0.970 | 0.999 |

> **Shocking fact:** with just 23 people, it's already better than 50/50. The intuition fails because it's not "someone shares *your* birthday" (that only needs 253 to reach 50%), it's "any pair among everyone."

---

## 2.12 The Matching Problem

A deck of $n$ pairs (or $n$ cards and $n$ envelopes) is randomly permuted. What's the probability that **at least one** item matches its pair?

Each matching event $A_i$ = "item $i$ is in its correct position." Inclusion–exclusion gives:

$$P(\text{at least one match}) = \sum_{k=1}^{n} (-1)^{k+1} \frac{1}{k!} = 1 - \frac{1}{2!} + \frac{1}{3!} - \frac{1}{4!} + \cdots$$

As $n \to \infty$ this approaches $1 - e^{-1} \approx 0.632$.

> **Example.** A secretary randomly stuffs 3 letters into 3 envelopes. $P(\text{at least one correct}) = 1 - \frac{1}{2} + \frac{1}{6} = \frac{2}{3}$. Equivalently, $1 - \frac{D_3}{3!} = 1 - \frac{2}{6} = \frac{2}{3}$.

---

## 2.13 The Coupon Collector Problem

There are $n$ distinct coupon types, each equally likely per box. How many boxes until you collect all $n$?

**Key insight:** Let $T$ be the number of boxes needed. After collecting $k-1$ types, the expected boxes to get a *new* type is $\frac{n}{n-(k-1)}$ (geometric with success probability $\frac{n-k+1}{n}$). By linearity of expectation:

$$E[T] = n\left(1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n}\right) = n H_n \approx n \ln n + \gamma n$$

where $H_n$ is the harmonic number and $\gamma \approx 0.577$ is the Euler–Mascheroni constant.

> **Example.** Collect all 6 faces of a die: $E[T] = 6(1 + \tfrac12 + \tfrac13 + \tfrac14 + \tfrac15 + \tfrac16) = 14.7$ rolls.
>
> Collect all 100 trading cards: $E[T] \approx 100(\ln 100 + 0.577) \approx 518$ boxes. This is why "collect all 100" is so hard!

---

## 2.14 Sampling Without Replacement vs With Replacement — Probabilities

These counting tools directly give probabilities.

> **Example 1.** Probability of drawing 2 aces when drawing 2 cards without replacement:
> $$P = \frac{\binom{4}{2}}{\binom{52}{2}} = \frac{6}{1326} = \frac{1}{221}$$

> **Example 2.** Probability of drawing 2 aces with replacement (order ignored or not):
> $$P(\text{both aces}) = \left(\frac{4}{52}\right)^2 = \frac{1}{169}$$

> **Example 3.** Poker: probability of "four of a kind."
> - Choose the rank: 13 ways. Choose which 4 suits: 1 way. Choose the 5th card: 48 ways.
> - $P = \frac{13 \times 48}{\binom{52}{5}} = \frac{624}{2{,}598{,}960} \approx 0.00024$.

---

## 2.15 When to Use Which Method — Decision Checklist

Ask yourself in order:

1. **Does order matter?**
   - Yes → permutation-style ($n^k$ if with replacement, ${}_nP_k$ if without).
   - No → combination-style ($\binom{n}{k}$ without replacement, stars & bars with replacement).
2. **Are objects distinguishable?**
   - Identical objects + distinct boxes → stars & bars.
3. **Do we allow repetition?**
   - Replacement ↔ repetition allowed.
4. **Are there "at least" conditions?** → Use complement or inclusion–exclusion.
5. **Counting all outcomes or favorable only?** → Compute both, then divide.

---

## 2.16 Worked Problems

**Problem 1.** How many 4-letter "words" can be formed from the letters of "PROBABILITY"? (Standard version: treat letters as distinct positions.)

- First, the letters: P,R,O,B,A,B,I,L,I,T,Y with duplicates B×2, I×2. Total arrangements of the 11 letters: $\frac{11!}{2!\,2!} = 9{,}979{,}200$. For 4-letter words, use casework or multinomial machinery — a classic exercise.

**Problem 2.** A committee of 3 men and 2 women from 6 men and 5 women.
- $\binom{6}{3} \cdot \binom{5}{2} = 20 \times 10 = 200$ committees.

**Problem 3.** In a hand of 5 cards, $P(\text{flush — all same suit})$.
- Choose suit (4), choose 5 of 13: $\frac{4\binom{13}{5}}{\binom{52}{5}} = \frac{5148}{2{,}598{,}960} \approx 0.00198$.

**Problem 4.** Arrangements of "TALLAHASSEE" (A×3, L×2, S×2, E×2, T, H):
- $\frac{11!}{3!\,2!\,2!\,2!} = 831{,}600$.

**Problem 5.** How many 6-digit PINs have at least one repeated digit?
- Total: $10^6$. All distinct: ${}_{10}P_6 = 151{,}200$. Answer: $10^6 - 151{,}200 = 848{,}800$.

---

## 2.17 Key Takeaways

- Multiplication principle is the foundation of all counting.
- Four sampling regimes: ordered/unordered × with/without replacement.
- Permutations: order matters → $\frac{n!}{(n-k)!}$ (or $n!$ for all).
- Combinations: order doesn't matter → $\binom{n}{k}$.
- Repetition allowed + order doesn't matter → stars & bars: $\binom{n+k-1}{n-1}$.
- Multinomial coefficients handle multiple identical groups.
- Inclusion–exclusion counts unions of overlapping sets.
- Derangements, birthday, matching, and coupon collector are the four famous problems — memorize their structure.
- **Linearity of expectation** (Module 4) makes the coupon collector easy once you know it.

**Next:** Module 3 — Conditional Probability, independence, and Bayes' theorem.
