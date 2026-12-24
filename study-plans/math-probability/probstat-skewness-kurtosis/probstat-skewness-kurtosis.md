# Skewness and Kurtosis

Two samples with similar means and standard deviations can differ in where their extreme values lie. **Skewness** tracks the balance of large deviations on either side of the mean. **Kurtosis** gives large deviations substantial weight in either direction.

## Why the sign matters

For each of the $n$ observations, measure its distance from the sample mean $\bar{x}$ in units of the sample standard deviation $s$. Write this signed distance as $z_i=(x_i-\bar{x})/s$. The sample must have nonzero spread for these distances to be defined.

Consider observations two standard deviations below and above the mean. Their cubed distances are $-8$ and $8$, so they cancel. Their fourth powers are both $16$, so together they contribute $32$. A single distance of $3$ contributes $81$ to the fourth-power sum. This explains why one unusual observation can change the estimate sharply.

## Adjusting for a finite sample

Estimating the center and spread from the same observations affects the moments. The adjusted Fisher sample skewness uses the following correction.

$$
g_1=\frac{n}{(n-1)(n-2)}\sum_{i=1}^n z_i^3
$$

A positive value indicates that positive cubed deviations dominate. A negative value indicates the opposite. A value close to zero is consistent with symmetry, though an asymmetric distribution can also have a zero third moment.

## Measuring excess relative to a normal distribution

A normal population has standardized fourth moment $3$. Subtracting this baseline gives **excess kurtosis**, which is zero for that population. The adjusted sample estimate requires at least four observations.

$$
g_2=\frac{n(n+1)\sum_{i=1}^n z_i^4}{(n-1)(n-2)(n-3)}
-\frac{3(n-1)^2}{(n-2)(n-3)}
$$

A large positive estimate can reflect a few observations far from the center. It does not tell you the probability of crossing a particular threshold. Two distributions can share these moments and still have different probabilities of extreme losses.

## Interpreting the labels

The exercise uses bands around zero so that small departures receive a neutral label. After rounding to four decimals, skewness between $-0.5$ and $0.5$ inclusive counts as approximately symmetric. Values below this band are left-skewed and values above it are right-skewed.

The corresponding band for excess kurtosis runs from $-1$ to $1$ inclusive. The middle label is **mesokurtic**, with **platykurtic** below and **leptokurtic** above. These cutoffs are conventions for this exercise. A sample in both middle bands can still come from a non-normal distribution.

## Common mistakes to avoid

- **Using unsigned distances.** Cubing absolute distances erases the direction of skew.
- **Mixing standard deviation conventions.** A spread calculated with denominator $n$ changes the standardized distances used in both adjustments.
- **Subtracting three twice.** The adjusted excess formula already accounts for the normal baseline.
- **Classifying before rounding.** A skewness of $0.50003$ rounds to the neutral boundary, so using the extra digits changes its label.