# Lower bound with no grouping information

In the [hidden model](model.md), no test with both errors at most $`1/3`$ exists if

```math
n \le 2^{-29}\frac{bd}{\varepsilon^2}.
```

This holds for $`d\ge 2`$, $`b\ge 1`$ and $`0\lt\varepsilon\le 1/10`$. The null groups can all be separable and every alternative can be i.i.d. In particular, the factor $`b`$ multiplies even the dimension term that appears in the [split bound](split.md).

The difficulty is the cap on **every** group. Expanding a mixture of i.i.d. states produces groups indexed by repeated draws. The chance that some group exceeds the cap can be large even when each group is small on average. We allow such draws and replace each oversized group by mixed singletons. A supply of mixed singletons already present in the expansion hides the positions of the group being replaced.

## Two mixtures

Write $`u=I/d`$ and $`D(\alpha,\beta)=\|\alpha-\beta\|_1/2`$. It suffices to exhibit mixtures of valid fixed nulls and valid fixed alternatives at distance strictly below $`1/3`$. Indeed, the probability of declaring the alternative would have to differ by at least $`1/3`$ on these mixtures. No measurement event can have a gap larger than their trace distance.

If $`n\le b`$, choose a basis vector uniformly and supply $`n`$ copies of its pure state. Each alternative has distance $`1-1/d`$ from $`u`$ on one site. The average batch is itself a legal single null group.

Henceforth $`n\gt b`$. Choose $`k`$ by the first line below. The next two bounds follow from rounding and the hypothesis on $`n`$.

```math
\begin{aligned}
k &= 256\lceil n/b\rceil,\\
n &\le bk/256,\\
k &\le 512n/b \le \frac{d}{2^{20}\varepsilon^2}.
\end{aligned}
```

Let $`P_1,\ldots,P_k`$ be independent draws of a random density matrix $`P`$ of mean $`u`$. Form the random marginal

```math
\rho = \frac{u}{2}+\frac{1}{2k}\sum_{i=1}^k P_i.
```

We need two properties of the law of $`P`$. The first is $`\Pr[D(\rho,u)\lt\varepsilon]\le 1/10`$. The second concerns the moments

```math
\begin{aligned}
\omega_t &= \mathbb E[P^{\otimes t}],\\
r_t &= d^t\mathrm{Tr}(\omega_t^2) \le t!
\end{aligned}
```

for all nonnegative integers $`t`$, with $`\omega_0=1`$. In particular $`r_0=r_1=1`$. We prove both properties below.

Let $`A=\mathbb E[\rho^{\otimes n}]`$. Conditioning the draw of the marginal on $`D(\rho,u)\ge\varepsilon`$ gives a mixture $`A_1`$ of valid i.i.d. alternatives with $`D(A,A_1)\le 1/10`$ by convexity. We use the **unconditioned** draw to construct a nearby mixture of nulls. This preserves independence of the $`P_i`$ in the expansion.

For each of the $`n`$ slots independently, draw label zero with probability $`1/2`$ and each label $`i\in\{1,\ldots,k\}`$ with probability $`1/(2k)`$. Put $`u`$ at each zero and $`P_i`$ at each occurrence of $`i`$. Averaging over the matrices for a fixed assignment gives a product of mixed singletons and one $`\omega_s`$ for each occupied positive label of multiplicity $`s`$. Averaging over assignments then gives $`A`$.

For each assignment replace every $`\omega_s`$ with $`s\gt b`$ by $`s`$ independent copies of $`u`$. Call the average of the resulting states $`A_0`$. Each fixed assignment after replacement specifies a legal product of groups. Each retained $`\omega_s`$ is a separable state with all one-site marginals $`u`$. The random assignment is only a prior over instances.

## One group at unknown positions

Consider $`M\ge s\ge 1`$ slots. Let $`\eta_B`$ place $`\omega_s`$ on a subset $`B`$ of size $`s`$ and independent $`u`$ elsewhere. Let $`\eta`$ average $`\eta_B`$ over uniform subsets, and write $`u_M=u^{\otimes M}`$. Then

```math
D(\eta,u_M) \le \frac{2s^2}{M}.
```

To see this, take independent uniform subsets $`B,C`$ of size $`s`$, and let $`T=|B\cap C|`$. Tracing out the positions outside the intersection gives

```math
d^M \mathrm{Tr}(\eta_B\eta_C)=r_T.
```

Indeed, each position outside the intersection contributes a factor $`1/d`$ because at least one of the two states has an independent $`u`$ there. The remaining two reductions are both $`\omega_T`$. Thus the chi-squared divergence relative to the maximally mixed state is

```math
\begin{aligned}
\chi^2(\eta\mid u_M)
 &=d^M\mathrm{Tr}((\eta-u_M)^2)\\
 &=\mathbb E[r_T-1].
\end{aligned}
```

The terms with zero or one common slot vanish. For $`2\le t\le s`$, count the $`t`$-subsets of $`B`$ contained in $`C`$ to obtain

```math
\begin{aligned}
\Pr[T=t] &\le \mathbb E\binom{T}{t}\\
 &=\binom{s}{t}\frac{\binom{s}{t}}{\binom{M}{t}}\\
 &\le \frac{(s^2/M)^t}{t!}.
\end{aligned}
```

With $`x=s^2/M\le 1/2`$, the moment bound gives $`\chi^2\le\sum_{t\ge 2}x^t\le 2x^2`$. Cauchy–Schwarz on the singular values yields $`D(\eta,u_M)\le\sqrt{\chi^2}/2`$. For $`x\gt 1/2`$ the bound follows from $`D\le 1`$.

## Replacing all oversized groups

Condition on the count $`L`$ of zeros and the counts $`S_i`$ of every positive label. The locations are now uniformly shuffled. Replace oversized groups in label order and apply the triangle inequality to successive **shuffled averages**.

At a step with $`S_i=s\gt b`$, pool its slots with the $`L`$ original zeros. First shuffle within this pool of $`M=s+L`$ slots, then tensor with the states of all other labels and shuffle all $`n`$ slots uniformly. This gives exactly the required conditional average at either endpoint of the step, since a uniform final shuffle absorbs the initial shuffle. The other labels have the same state at the two endpoints, including those already replaced. Tensoring and shuffling cannot increase trace distance. The cost is therefore at most $`2s^2/(s+L)`$. The same original zeros can be used at every step because each comparison is between two averages.

For $`s\ge 1`$ the conditional law of $`L`$ given just $`S_i=s`$ is binomial with $`n-s`$ trials and success probability $`k/(2k-1)\ge 1/2`$. Thus $`s+L`$ stochastically dominates $`1+Z`$ for $`Z\sim\mathrm{Bin}(n-1,1/2)`$. One can couple the first $`s-1`$ coin flips in $`Z`$ to sure successes and increase the success probabilities of the remaining flips. Hence

```math
\begin{aligned}
\mathbb E[(s+L)^{-1}\mid S_i=s]
 &\le \mathbb E[(1+Z)^{-1}]\\
 &=\frac{2(1-2^{-n})}{n}\le\frac{2}{n}.
\end{aligned}
```

The equality follows by integrating $`\mathbb E[z^Z]=((1+z)/2)^{n-1}`$ from zero to one. Set $`p=1/(2k)`$, $`S\sim\mathrm{Bin}(n,p)`$ and $`U\sim\mathrm{Bin}(n-2,p)`$. Convexity and the sum of the step costs give

```math
\begin{aligned}
D(A,A_0)
 &\le \frac{4k}{n}\mathbb E[S^2\mathbf 1_{\{S\gt b\}}]\\
 &\le 8k(n-1)p^2\Pr[U\ge b-1]\\
 &=\frac{2(n-1)}{k}\Pr[U\ge b-1].
\end{aligned}
```

Here $`S^2\le 2S(S-1)`$ on the event of replacement. Counting ordered pairs of successes leaves at least $`b-1`$ further successes required among the other trials.

For $`b=1`$ the probability equals one. For $`b\ge 2`$ put $`h=b-1`$. A union bound gives

```math
\begin{aligned}
\Pr[U\ge h]
 &\le \binom{n-2}{h}p^h\\
 &\le (enp/h)^h\le (e/256)^h,
\end{aligned}
```

since $`np\le b/512`$ and $`b\le 2h`$. In both cases

```math
D(A,A_0)\le \frac{b}{128}(e/256)^{b-1}
\le \frac{1}{128},
```

using $`b\le 2^{b-1}`$. This makes $`D(A_0,A_1)\le 1/128+1/10\lt 1/3`$ as required, once we establish the two properties of the random marginal.

## Choosing the random marginal

### Dimensions at least 16

Take $`P`$ to be a Haar random rank-one projector on $`\mathbb C^d`$. The [Haar moment identity](../references/RELATED_WORK.md#harrow2013) gives

```math
\begin{aligned}
\omega_t &= \frac{\Pi_{\mathrm{sym},t}}{\binom{d+t-1}{t}},\\
r_t &= \frac{d^t}{\binom{d+t-1}{t}}\le t!.
\end{aligned}
```

Here the numerator in the first line projects onto the symmetric subspace, whose dimension is the denominator. In particular the mean is $`u`$.

If $`k\le d/2`$, the span of the sampled vectors has dimension at most $`k`$. Measuring its projector gives a probability gap of at least $`(1-k/d)/2\ge 1/4`$ between $`\rho`$ and $`u`$.

For $`k\gt d/2`$ put $`Y_i=P_i-u`$, $`X=k^{-1}\sum_{i} Y_i`$ and $`V=\mathrm{Tr}(X^2)`$. Then

```math
\begin{aligned}
\mathbb E V &= \frac{1-1/d}{k},\\
\mathrm{Var}(V)
 &= \frac{2(k-1)(d-1)}{k^3d^2(d+1)}.
\end{aligned}
```

In fact $`\mathrm{Tr}(Y_i^2)=1-1/d`$ deterministically. The random part of $`k^2 V`$ is twice the sum over unordered pairs of $`\mathrm{Tr}(P_{i} P_{j})-1/d`$. Distinct pairs are uncorrelated by conditioning on a shared index if present. The second moment of $`\mathrm{Tr}(P_{i} P_{j})`$ for independent draws is $`2/[d(d+1)]`$ by the Haar identity with $`t=2`$. Chebyshev's inequality at half the mean yields

```math
\Pr[V\lt 1/(4k)]\le \frac{8}{d^2-1}.
```

In the expansion of $`\mathbb E\mathrm{Tr}(X^4)`$, terms with an index occurring once vanish by centering. There are $`k`$ single-index terms before normalization, each at most one because $`\mathrm{Tr}(Y_i^4)\le\mathrm{Tr}(Y_i^2)^2`$. The other terms consist of $`3k(k-1)`$ arrangements of two pairs. For Hermitian $`B,C`$, Hilbert–Schmidt Cauchy–Schwarz gives

```math
|\mathrm{Tr}(BCBC)|\le\mathrm{Tr}(B^2C^2).
```

Thus each pairing contributes at most $`1/d`$ in expectation, using independence and $`\mathbb E[Y_i^2]=(1-1/d)u`$. It follows that

```math
\mathbb E\mathrm{Tr}(X^4)
 \le \frac{1}{k^3}+\frac{3}{dk^2}
 \le \frac{5}{dk^2}.
```

Markov's inequality gives $`\mathrm{Tr}(X^4)\le 100/(dk^2)`$ except with probability at most $`1/20`$. Since $`8/(d^2-1)+1/20\lt 1/10`$, both desired moment bounds hold with probability at least $`9/10`$. On this event Hölder's inequality on the singular values gives

```math
\begin{aligned}
D(\rho,u)&=\tfrac14\|X\|_1\\
 &\ge \frac{V^{3/2}}{4\sqrt{\mathrm{Tr}(X^4)}}\\
 &\ge \frac{1}{320}\sqrt{d/k}
 \ge \varepsilon.
\end{aligned}
```

### Dimensions 2 through 15

A diagonal construction keeps the alternatives i.i.d. in these dimensions as well. Let $`H`$ be diagonal with $`\lfloor d/2\rfloor`$ entries of each sign $`\pm1`$ and all remaining entries zero. For a uniform random sign $`\xi`$ set

```math
P=(I+\xi H)/d.
```

This is a density matrix of mean $`u`$. Write $`v=\mathrm{Tr}(H^2)/d\in[2/3,1]`$. For an independent copy $`P'`$ with sign $`\xi'`$, we have $`d\mathrm{Tr}(PP')=1+v\xi\xi'`$. Consequently for $`t\ge 1`$,

```math
\begin{aligned}
r_t&=\mathbb E[(d\mathrm{Tr}(PP'))^t]\\
 &=\tfrac12((1+v)^t+(1-v)^t)\\
 &\le 2^{t-1}\le t!,
\end{aligned}
```

where the expression is nondecreasing in $`v`$.

Let $`W`$ be the sum of the $`k`$ independent signs. The largest point mass of $`W`$ is the central binomial probability, since $`k`$ is even. Its square satisfies

```math
\begin{aligned}
\left(2^{-k}\binom{k}{k/2}\right)^2
 &=\prod_{j=1}^{k/2}\left(\frac{2j-1}{2j}\right)^2\\
 &\le \prod_{j=1}^{k/2}\frac{2j-1}{2j+1}
 =\frac{1}{k+1}.
\end{aligned}
```

The possible values of $`W`$ are spaced by two. At most $`1+\sqrt{k}/32`$ of them have absolute value below $`\sqrt{k}/32`$. Their combined probability is at most $`1/\sqrt{k}+1/32\le 3/32`$ since $`k\ge256`$. Otherwise

```math
\begin{aligned}
D(\rho,u)&=\frac{v|W|}{4k}\\
 &\ge \frac{1}{192\sqrt{k}}\\
 &\ge \frac{1}{768}\sqrt{d/k}
 \ge \varepsilon.
\end{aligned}
```

This proves both properties in the remaining dimensions and completes the lower bound.
