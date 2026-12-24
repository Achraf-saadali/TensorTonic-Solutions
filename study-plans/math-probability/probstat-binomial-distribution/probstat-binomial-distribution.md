# Binomial Distribution

The binomial distribution models the number of successes in a fixed number of independent trials, each with the same probability of success. It is one of the most fundamental discrete distributions in statistics and machine learning.

## Setup and Parameters

A random variable $X \sim \text{Binomial}(n, p)$ counts the number of successes in $n$ independent Bernoulli trials, where each trial succeeds with probability $p$ and fails with probability $q = 1 - p$.

Parameters:

- $n$: number of trials (positive integer)
- $p$: probability of success on each trial ($0 \leq p \leq 1$)

The support is $k \in \{0, 1, 2, \ldots, n\}$.

## Probability Mass Function (PMF)

The probability of observing exactly $k$ successes is:

$$
P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \quad k = 0, 1, \ldots, n
$$

Each term has a clear interpretation:

- $\binom{n}{k}$: the number of ways to choose which $k$ of the $n$ trials are successes.
- $p^k$: the probability that those $k$ trials all succeed.
- $(1-p)^{n-k}$: the probability that the remaining trials all fail.

The PMF is symmetric when $p=0.5$. It skews right for $0<p<0.5$ and left for $0.5<p<1$. At $p=0$ or $p=1$ the count is certain.

## Mean and Variance

$$
E[X] = np \qquad \text{Var}(X) = np(1-p)
$$

The mean follows from linearity of expectation: $X = \sum_{i=1}^n X_i$ where each $X_i \sim \text{Bernoulli}(p)$, so $E[X] = \sum E[X_i] = np$. The variance uses the independence of trials: $\text{Var}(X) = \sum \text{Var}(X_i) = np(1-p)$.

The variance is maximized when $p = 0.5$ and approaches zero as $p \to 0$ or $p \to 1$. This reflects the intuition that outcomes are most uncertain when success and failure are equally likely.

## Connection to the Bernoulli Distribution

The Bernoulli distribution is the special case $\text{Binomial}(1, p)$. A Bernoulli trial has only two outcomes (success/failure, 1/0). The binomial is the sum of $n$ independent Bernoulli trials, making it the natural generalization for counting successes.

## Tail Probability

The **tail probability** $P(X \geq t)$ is the probability of observing at least $t$ successes:

$$
P(X \geq t) = \sum_{k=t}^{n} \binom{n}{k} p^k (1-p)^{n-k}
$$

With three independent trials and $p=0.4$, exactly two successes have probability $3(0.4)^2(0.6)=0.288$. All three succeed with probability $0.064$, so the chance of **at least two** is $0.352$. Excluding the threshold would miss most of this probability.

## Normal Approximation

For fixed $0<p<1$, the standardized count approaches a standard normal distribution as $n$ grows.

$$
\frac{X - np}{\sqrt{np(1-p)}} \xrightarrow{d} \mathcal{N}(0, 1)
$$

The rule of thumb is that the approximation is reasonable when $np \geq 5$ and $n(1-p) \geq 5$. A continuity correction (adding $\pm 0.5$ to the boundary value) improves accuracy when using the normal CDF to approximate binomial probabilities.

## Cumulative Distribution Function

The CDF $F(k)=P(X\le k)$ includes $k$. For integer $t$, the complementary event to at least $t$ successes is at most $t-1$, giving $P(X\ge t)=1-F(t-1)$.

## Applications in Machine Learning

**Click-through rate.** A binomial model for the number of clicks assumes independent impressions with a common click probability. Repeated visits by the same user can break independence.

**A/B testing**: Comparing two variants uses binomial proportions. The number of conversions in each group is binomial, and the test determines whether the observed difference in conversion rates is statistically significant or could arise by chance.

**Dropout.** When each of $n$ units is independently retained with probability $p$, the number retained is binomial. With inverted dropout, training scales the retained values by $1/p$ so no scaling is needed at evaluation.

**Binary classification metrics**: With $n$ test samples, the number of correct predictions follows a binomial distribution (under certain assumptions), which allows construction of confidence intervals for accuracy and enables comparison between models.

## Common mistakes to avoid

- **Counting one sequence.** Several arrangements can yield the same success count.
- **Skipping zero.** All trials can fail, so the first entry represents zero successes.
- **Excluding the threshold.** Exactly the threshold counts toward an inclusive upper tail.
- **Assuming symmetry.** Unequal success and failure probabilities can make the two tails very different.