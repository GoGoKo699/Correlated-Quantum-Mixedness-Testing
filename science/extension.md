# A split with a bounded number of crossing registers

The [original split](split.md) keeps all groups intact. We now allow the receiver to know that **most** registers belong to groups on one side, without learning their identities.

## Result

Keep the [common-marginal testing model](model.md) with dimension $`d\ge2`$, integer group cap $`b\ge1`$ and $`0\lt\varepsilon\le1/10`$. Every instance is a product across fixed groups. Inside a group, arbitrary entanglement is allowed. A specified split L,R has both sizes at least n/3. Count all registers in every group touching both sides. Their total must be at most $`\alpha n`$, where $`0\le\alpha\le1`$. Individual group labels are hidden. This bounds the **total size** of the crossing groups, not just the number of sites needed to repair the split.

Test the shared marginal against $`u=I/d`$ with trace-distance gap $`\varepsilon`$, allowing any joint measurement and both errors at most 1/3. The sufficient sample count is

```math
O\!\left(\frac{d+b\sqrt d+\alpha bd}{\varepsilon^2}\right).
```

For $`\alpha\ge20\varepsilon`$ this is also necessary up to absolute constants. The first two terms are necessary for every α, so the bound also matches when the third is dominated by them. In the remaining small-contamination regime we give no matching lower bound on the additional term. The sufficient constant 20 in the range restriction is not claimed sharp.

## Upper bound without locating the bad comparisons

Measure the same cross-side SWAP average C as in [the split test](split.md). Write $`m=|L|,\,l=|R|`$ and

```math
q=\mathrm{Tr}(\rho^2),\quad \Delta=q-1/d,\quad
h=4\varepsilon^2/d,\quad M=\max(h,\Delta).
```

Declare the alternative above $`1/d+h/2`$. The true purity lies at least M/2 from this threshold since the alternative implies $`\Delta\ge h`$. Let the full batch state be σ. Use the seminorm $`\|A\|_\sigma^2=\mathrm{Tr}(\sigma A^\dagger A)`$, which obeys the triangle inequality by the Hilbert–Schmidt norm of $`A\sqrt\sigma`$.

Split $`C-qI`$ into same-group and different-group sums of $`S_{ij}-qI`$, both divided by ml. A crossing group of size s supplies at most $`s^2/4\le bs/4`$ same-group comparisons. Since each centered swap has norm at most two, the same-group part has operator norm at most $`9\alpha b/(2n)`$.

Independently color each **whole group** red or blue with equal probability, as a mathematical device only. Take A to be the red sites on the left and B the blue sites on the right. Every eligible different-group pair enters with probability 1/4 and no same-group pair enters. Thus the different-group part equals the color average of

```math
\frac{4}{ml} Z_{A,B},\qquad
Z_{A,B}=\sum_{i\in A,j\in B}(S_{ij}-qI).
```

For fixed colors, reductions on A and B are independent. Each is still a product over groups of size at most b with common marginal ρ. Even though a group may originally meet both sides, only its sites of the selected side enter. With $`a=|A|, c=|B|`$ and $`v=2(\sqrt d+b)\sqrt q`$, the [ordered covariance calculation](split.md#ordered-second-moments-on-one-side) gives

```math
\|Z_{A,B}\|_\sigma^2\le
 \Delta v(ac^2+a^2c)+v^2ac .
```

Indeed the normalized side covariance norms are at most v/a and v/c, and multiplying the variance bound by $`a^2c^2`$ gives the formula. Empty rectangles have Z equal to zero. Applying convexity of squared norm and using $`a\le m,c\le l`$ gives the squared seminorm of the different-group part at most

```math
16\left[\Delta v(1/m+1/l)+v^2/(ml)\right]
\le 16(6\Delta v/n+9v^2/n^2).
```

No statement about simultaneously measurable swaps has been used.

Take $`n\ge2^{16}(d+b\sqrt d+\alpha bd)/\varepsilon^2`$. The split estimate $`\sqrt q/M\le\sqrt d/(3\varepsilon^2)`$ gives $`v/(nM)\le 2/(3\cdot2^{16})`$. The same-group bound divided by M is at most $`9/(8\cdot2^{16})`$. The triangle inequality therefore gives $`\|C-qI\|_\sigma\le M/16`$. Spectral Markov applied to the squared deviation bounds the error by $`4/16^2`$. The measurement itself needs no coloring and no hidden labels.

## Lower bound with a deterministic crossing budget

All trusted-split instances are legal. The [two original lower bounds](split.md#lower-bounds-with-the-full-partition) apply even with full group labels. In particular we may assume

```math
 n\gt \frac{b\sqrt d}{32\varepsilon^2}.
```

Now suppose $`20\varepsilon\le\alpha\le1`$ and

```math
 n\le 2^{-31}\alpha bd/\varepsilon^2.
```

We will contradict a successful test. Throughout use a fixed near-half split in both hypotheses. The assumptions imply $`\alpha n/b\gt 20\sqrt d/(32\varepsilon)\gt 8`$. Choose

```math
w=\alpha/4,\qquad k=256\lceil\alpha n/b\rceil,\qquad
\varepsilon'=\frac{\varepsilon}{2w}=\frac{2\varepsilon}{\alpha}.
```

Thus $`\varepsilon'\le1/10`$ and $`256\le k\le512\alpha n/b\le d/(2^{20}(\varepsilon')^2)`$ with k even.

### Alternative and its unconditioned expansion

Use the random states $`P_1,\ldots,P_k`$ drawn independently as in [Choosing the random marginal](hidden-lower.md#choosing-the-random-marginal). That lemma gives mean u, moment states $`\omega_s=\mathbb E P_1^{\otimes s}`$ with $`d^s\mathrm{Tr}(\omega_s^2)\le s!`$, and

```math
D\left(\tfrac12u+\tfrac1{2k}\sum_iP_i,u\right)
\ge\varepsilon'
```

with probability at least 9/10. Here D denotes half trace norm of the difference. The lemma uses [Haar moments](../references/RELATED_WORK.md#harrow2013) for $`d\ge16`$ and paired diagonal signs in smaller dimensions. Take instead

```math
\rho=(1-w)u+\frac wk\sum_i P_i .
```

The distance is multiplied by 2w, so conditioning on $`D(\rho,u)\ge\varepsilon`$ changes the mixture $`\mathbb E\rho^{\otimes n}`$ by distance at most 1/10. Each conditioned alternative is an independent batch.

Expand the **unconditioned** mixture by drawing labels independently at every site, with mass $`1-w`$ on the singleton label 0 and mass $`r=w/k`$ to each positive label. After averaging the states at fixed labels, zeros yield u singletons and each positive label with multiplicity s yields one separable group $`\omega_s`$.

### Enforce the group cap first

Replace every group of size greater than b by independent u singletons. A simple union bound on whether any oversized group exists can be large. Use instead the [shuffled replacement argument](hidden-lower.md#replacing-all-oversized-groups). Conditional on label counts, positions are uniform even though the observer knows the split, which was fixed in advance. Pool a group of size s with the original L₀ zero labels. The moment bound and the intersection calculation in [One group at unknown positions](hidden-lower.md#one-group-at-unknown-positions) charge at most $`2s^2/(s+L_0)`$ in distance between shuffled averages. Conditional on this multiplicity alone, L₀ is binomial on the remaining n−s trials with parameter $`(1-w)/(1-r)\ge1/2`$. Hence $`\mathbb E[1/(s+L_0)\mid s]\le2/n`$ for positive s, just as in that argument.

For $`S\sim\mathrm{Bin}(n,r)`$ and $`U\sim\mathrm{Bin}(n-2,r)`$, summing the costs bounds the change by

```math
\frac{4k}{n}\mathbb E[S^2\mathbf 1_{\{S>b\}}]
\le 8k(n-1)r^2\Pr(U\ge b-1)
\le \frac{\alpha b}{512}(e/512)^{b-1}
\le\frac1{512}.
```

The first inequality uses $`S^2\le2S(S-1)`$ for $`S>b`$ and counts ordered pairs of successes. The second uses $`nr\le b/1024`$ and the binomial union bound for $`b\ge2`$. For b=1 the probability is one.

### Enforce the crossing cap separately

Before any replacements the number J of positive-label sites is binomial with mean $`\alpha n/4`$. If $`J>\alpha n`$, replace **the entire assignment** by independent u singletons. This final change costs at most

```math
\Pr(J>\alpha n)\le(e/4)^{\alpha n}\lt 0.05,
```

by the exponential binomial bound and $`\alpha n>8`$. All other assignments have at most that many active sites, and every crossing group lies inside the active sites. Every resulting null component now meets both hard constraints. The intermediate oversized-group calculation used unrestricted shuffling **before** this last correction, so no conditional uniformity across a constrained split was assumed.

The total distance to the mixture of valid alternatives is at most $`1/10+1/512+0.05\lt1/3`$. A successful decision would require a probability gap of at least 1/3. This gives the claimed additional lower bound. Taking the maximum of the three necessary terms is equivalent up to an absolute factor to their sum.

## What the extra term measures

[Independent-copy spectrum testing](https://arxiv.org/abs/1501.05028) supplies the singleton obstruction, and the [pair sharing estimate](shareability.md) remains essential for the independent rectangles. Here a hard cap on potentially invalid comparisons produces an interpolating penalty. There is no permission to change a marginal or to correlate different groups.

Run `python3 verification/check_extension.py` for the exact color identity and finite binomial checks.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check_extension.py)
