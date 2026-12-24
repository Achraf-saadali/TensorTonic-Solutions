# Discrete Moments

The first two raw moments are the mean and the mean of the squares. **Variance** measures spread by centering the values before squaring, which makes it the second central moment. This distinction matters whenever the mean differs from zero.

## Expected Value (First Moment)

The **expected value** (or mean) of a discrete random variable $X$ with values $x_1, x_2, \ldots$ and corresponding probabilities $p_1, p_2, \ldots$ is:

$$
E[X] = \sum_{i} x_i \cdot p_i
$$

The expected value is a probability-weighted average: it is the long-run average value of $X$ over many independent realizations. Note that $E[X]$ need not be a value that $X$ can actually take. For example, the expected value of a fair die roll is $E[X] = (1+2+3+4+5+6)/6 = 3.5$, which is not a possible outcome.

## Second Moment (Raw)

The **second moment** (or mean of the square) is:

$$
E[X^2] = \sum_{i} x_i^2 \cdot p_i
$$

This measures the average squared value. Unlike variance, this quantity depends on where the origin lies. The second moment is always non-negative and satisfies $E[X^2] \geq (E[X])^2$ by Jensen's inequality (since $x^2$ is convex).

## Variance and Standard Deviation

A variable taking $1$ and $5$ with equal probability has mean $\mu=3$ and second raw moment $(1+25)/2=13$. Its squared deviations are both $4$. Subtracting the squared mean from the second moment recovers the same variance, $13-9=4$.

$$
\text{Var}(X) = E[(X - \mu)^2] = E[X^2] - (E[X])^2
$$

Expanding the square explains the identity. The middle term has expectation $-2\mu E[X]=-2\mu^2$, leaving

$$
E[(X-\mu)^2]=E[X^2]-\mu^2.
$$

When the values cluster tightly around a large mean, subtracting two nearly equal moments can lose precision. Adding a million to both outcomes in the example leaves their deviations at $-2$ and $2$. Their variance is still $4$, even though both raw moments have grown. Centering before squaring keeps the calculation on the scale of the spread. The **standard deviation** is the square root of variance, so it is $2$ in the example and has the same units as $X$.

Variance is always non-negative: $\text{Var}(X) \geq 0$, with equality if and only if $X$ is a constant (deterministic).

## Linearity of Expectation

One of the most powerful properties of expectation is **linearity**:

$$
E[aX + bY + c] = aE[X] + bE[Y] + c
$$

This holds **regardless of whether $X$ and $Y$ are independent**. It is used extensively in algorithm analysis, where we decompose a complex random variable into simpler indicator variables. For example, the expected number of fixed points of a random permutation is 1, proved elegantly by summing $n$ indicator variables each with expectation $1/n$.

## Variance of Sums

For the variance of a sum:

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
$$

If $X$ and $Y$ are **independent**, the covariance is zero, so:

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)
$$

For $n$ independent observations with the same variance, summing multiplies the variance by $n$ and dividing the sum by $n$ divides the variance by $n^2$. This leaves $\text{Var}(\bar X)=\text{Var}(X)/n$.

## Moment Generating Functions

The **moment generating function** (MGF) is defined as:

$$
M_X(t) = E[e^{tX}] = \sum_{i} e^{t x_i} p_i
$$

The $k$-th moment is obtained by differentiating $k$ times and evaluating at $t=0$: $E[X^k] = M_X^{(k)}(0)$. MGFs are useful for proving distributional results: if two random variables have the same MGF, they have the same distribution. The MGF of a sum of independent variables is the product of individual MGFs, which greatly simplifies derivations.

## Applications in Machine Learning

**Reinforcement learning**: The expected reward $E[R] = \sum_r r \cdot P(R=r)$ is the quantity that RL algorithms optimize. Policy gradient methods estimate this expectation through sampling. The variance of returns determines the stability of training and motivates variance reduction techniques like baselines and advantage estimation.

**Risk assessment and decision theory**: In portfolio theory, the mean represents expected return and the variance represents risk. Mean-variance optimization (Markowitz theory) finds the portfolio with the best risk-return tradeoff. Similarly, in decision theory, expected utility $E[U(X)] = \sum_i U(x_i) p_i$ guides optimal decision-making under uncertainty.

**Loss variability.** Two models can have the same expected loss even if one occasionally makes very costly errors. The second moment gives those large losses more weight.

## Common mistakes to avoid

- **Weighting outcomes equally.** Rare outcomes contribute less than equally sized common outcomes.
- **Squaring probabilities.** The second raw moment squares the outcomes while retaining their weights.
- **Ignoring the center.** The second raw moment equals variance only for a zero mean.
- **Confusing units.** Variance carries squared units while standard deviation shares the original units.