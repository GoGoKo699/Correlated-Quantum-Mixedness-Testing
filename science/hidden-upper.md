# Testing without group labels

A few pairs drawn from the same group can distort the mean of a SWAP measurement. With hidden groups we cannot remove them. We can bound their contribution in operator norm and control the other pairs by counting how their groups overlap.

## Test

Use the notation of the [testing model](model.md). With $`N=\binom n2`$ measure

```math
A=\frac1N\sum_{i\lt j} S_{ij}.
```

Reject when the outcome exceeds $`1/d+2\varepsilon^2/d`$. We show that if $`n\ge1024bd/\varepsilon^2`$ then

```math
\Pr\{|A-q|\ge M/4\}\le 1/12,
\qquad M=\max(\Delta,4\varepsilon^2/d).
```

Together with the [lower bound](hidden-lower.md), this determines the sample order even when the receiver has unlimited quantum memory.

## Same-group pairs

For the analysis only, write $`A-qI=B+C`$. In both sums keep the denominator $`N`$ and use terms $`T_{ij}=S_{ij}-qI`$. Put the same-group pairs in $`B`$ and all other pairs in $`C`$. Each position has at most $`b-1`$ partners in its own group and $`\|T_{ij}\|_\infty\le2`$. Consequently

```math
\|B\|_\infty\le \frac{2(b-1)}{n-1}
\le \frac{4b}{n}.
```

This bounds the effect of these pairs even when their expected values have the wrong sign.

## Distinct-group pairs

Each term in $`C`$ has expectation zero. Expand $`\langle C^2\rangle`$ as a sum over **ordered** pairs of edges. Fix the first edge between groups $`G,H`$.

- If the second edge visits neither group, independence makes the contribution zero.
- If it visits just one of the groups, there are at most $`2bn`$ choices. Trace over the two groups visited only once. On the shared group the expression becomes the ordered product of $`\rho-qI`$ at two positions, possibly the same position. Indeed tracing a swap against $`\rho`$ on one factor gives $`\rho`$ on the other. State-weighted Cauchy–Schwarz bounds the absolute expectation by

```math
\begin{aligned}
\mathrm{Tr}[\rho(\rho-qI)^2]
 &\le\mathrm{Tr}[\rho(\rho-u)^2]\\
 &\le\mathrm{Tr}[(\rho-u)^2]=\Delta .
\end{aligned}
```

The first inequality uses the minimizing scalar $`q`$. The second uses $`0\le\rho\le I`$.

- If the second edge also joins $`G,H`$, it has at most $`b^2`$ choices. The product has norm at most four, including when the two edges coincide.

There are at most $`N`$ first edges. Since $`N\ge n^2/4`$,

```math
\begin{aligned}
\langle C^2\rangle
 &\le (2bn\Delta+4b^2)/N\\
 &\le 8b\Delta/n+16b^2/n^2 .
\end{aligned}
```

## Putting the pieces together

The operators need not commute. Positivity of $`(B-C)^2`$ gives

```math
\begin{aligned}
\langle(A-qI)^2\rangle
 &\le 2\|B\|_\infty^2+2\langle C^2\rangle\\
 &\le 16b\Delta/n+64b^2/n^2 .
\end{aligned}
```

This is a second moment about the desired purity, even if the statistic is biased. At the stated sample size, $`b/(nM)\le 1/4096`$. Markov's inequality applied to the squared deviation gives an error probability at most

```math
16\left(\frac{16}{4096}
+\frac{64}{4096^2}\right)\lt\frac1{12}.
```

The [finite circuit](circuit.md) uses the resulting margin. No grouping information is used in the decision.
