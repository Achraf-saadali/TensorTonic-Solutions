# Poisson Distribution

The Poisson distribution models the number of events occurring in a fixed interval of time or space, when events happen independently at a constant average rate. It is the go-to distribution for counting rare or sporadic events.

## Definition and PMF

A random variable $X \sim \text{Poisson}(\lambda)$ has the probability mass function:

$$
P(X = k) = \frac{\lambda^k e^{-\lambda}}{k!}, \quad k = 0, 1, 2, \ldots
$$

where $\lambda > 0$ is both the mean and the rate parameter. Unlike the binomial, the Poisson has no upper bound on $k$ (though probabilities become vanishingly small for large $k$). The distribution is right-skewed for small $\lambda$ and approaches symmetry as $\lambda$ grows.

## Mean and Variance

A remarkable property of the Poisson distribution is that mean and variance are equal:

$$
E[X] = \lambda \qquad \text{Var}(X) = \lambda
$$

This equality is called **equidispersion**. Sample variance naturally fluctuates around its target. A persistent excess over the mean can indicate that rates vary across intervals or events arrive in clusters.

## Connection to the Binomial

The Poisson arises as a limit of the binomial when:

- $n \to \infty$ (many trials)
- $p \to 0$ (each trial has small probability)
- $np \to \lambda$ (the expected count stays finite)

$$
\lim_{n \to \infty} \binom{n}{k} p^k (1-p)^{n-k} = \frac{\lambda^k e^{-\lambda}}{k!}
$$

This makes the Poisson the natural model for counting rare events among many opportunities. Whenever we have a large number of independent trials each with a small probability of success, the Poisson approximation is appropriate.

## The Poisson Process

For a **Poisson process** with rate $r$ per time unit, the interval length determines the expected count.

- An interval of length $t$ has expected count $\lambda=rt$ and count distribution $\text{Poisson}(rt)$.
- The time between consecutive events has an exponential distribution with rate $r$.
- Events in non-overlapping intervals are independent.

The Poisson process is the continuous-time analog of the Bernoulli process and serves as a building block for more complex stochastic models.

## CDF and Tail Probabilities

The cumulative distribution function is:

$$
F(k) = P(X \leq k) = \sum_{i=0}^{k} \frac{\lambda^i e^{-\lambda}}{i!}
$$

If the expected count is 2, then $P(X=0)=e^{-2}$ and $P(X=1)=2e^{-2}$. Their sum $F(1)=3e^{-2}\approx0.406$ leaves about $0.594$ for two or more events. A finite list of probabilities usually sums to less than one because larger counts remain possible.

## Special Case: Zero Events

The probability of observing no events is:

$$
P(X = 0) = e^{-\lambda}
$$

The probability of zero events decreases exponentially with the expected count. For $\lambda=1$ it is about 36.8%, and for $\lambda=5$ it is about 0.67%.

## Sum of Poissons

If $X \sim \text{Poisson}(\lambda_1)$ and $Y \sim \text{Poisson}(\lambda_2)$ are independent, then $X + Y \sim \text{Poisson}(\lambda_1 + \lambda_2)$. This **reproductive property** makes the Poisson convenient for aggregating counts from multiple independent sources.

## Applications in Machine Learning

**Web traffic modeling**: The number of requests to a server in a given second often follows a Poisson distribution. This enables capacity planning: $P(X > \text{threshold})$ gives the probability of exceeding server capacity.

**Anomaly detection.** A count deep in the upper tail is unusual under the model. The count alone cannot identify the cause of a traffic spike.

**Natural language processing**: The Poisson distribution models word frequencies in documents. The number of occurrences of a rare word in a text of fixed length approximately follows a Poisson distribution, which is used in topic models and information retrieval.

**Queueing theory**: Arrival processes in queueing systems are typically modeled as Poisson. This determines expected wait times, queue lengths, and server utilization, metrics relevant to load balancing in distributed ML serving systems.

## Common mistakes to avoid

- **Ignoring interval length.** Doubling the observation time doubles the expected count at a fixed rate.
- **Starting at one.** An interval can contain no arrivals at all.
- **Renormalizing a partial list.** The omitted counts beyond the cutoff still carry probability.
- **Dropping the endpoint.** The cumulative probability includes the count at the cutoff.