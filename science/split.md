# A trusted split suffices

Under the [common marginal promise](model.md), the number of registers needed with a trusted split or with the full partition is

```math
\Theta\!\left(\frac{d+b\sqrt d}{\varepsilon^2}\right).
```

Any site on the left is independent of any site on the right. Pairs within either side can still be entangled, so controlling the variance requires a bound on their combined contribution.

## Test and guarantee

Write $`u=I/d`$, $`q=\mathrm{Tr}\,\rho^2`$, and $`\Delta=q-1/d=\|\rho-u\|_2^2`$. Let the two sides $`L,R`$ have sizes $`m_L,m_R\ge n/3`$, with no group crossing the split. For the swap $`S_{ij}`$ of registers $`i,j`$, measure the single observable

```math
C=\frac{1}{m_Lm_R}
  \sum_{i\in L,\,j\in R}S_{ij}.
```

Reject mixedness when the measured eigenvalue exceeds $`1/d+2\varepsilon^2/d`$. The swaps can fail to commute. All probabilities below refer to the spectral measurement of their average.

Define $`h=4\varepsilon^2/d`$ and $`M=\max(\Delta,h)`$. We prove that

```math
\begin{gathered}
n\ge 1024\,\frac{d+b\sqrt d}{\varepsilon^2}
\quad\Longrightarrow\\
\Pr\{|C-q|\ge M/4\}\le 1/12.
\end{gathered}
```

Under the null, $`\Delta=0`$. Under the alternative, $`2\varepsilon\le\|\rho-u\|_1\le\sqrt{d\Delta}`$, so $`\Delta\ge h`$. Thus $`q`$ lies at least $`M/2`$ from the threshold on the correct side in either case. The estimate leaves room for an additional measurement error of $`h/4`$ on the event $`|C-q|\lt M/4`$.

Given the full partition, accumulate whole groups until reaching $`n/3`$ registers. The total is below $`n/3+b`$, at most $`2n/3`$ when $`n\ge 3b`$. The sample bound above ensures this condition.

## Ordered second moments on one side

Let $`F_1,\ldots,F_{d^2-1}`$ be a Hilbert–Schmidt orthonormal basis of traceless Hermitian matrices. Put $`r_a=\mathrm{Tr}(\rho F_a)`$. Then $`\rho=u+\sum_a r_a F_a`$ and $`\|r\|_2^2=\Delta`$. On one side of size $`m`$, set

```math
\begin{aligned}
X_a&=\frac1m\sum_i(F_a^{(i)}-r_a I),\\
K_{ac}&=\langle X_a X_c\rangle .
\end{aligned}
```

Here $`\langle\cdot\rangle`$ is expectation in the supplied state and superscripts indicate sites. The operators are centered. The matrix $`K`$ can have complex entries, so we use its Frobenius norm $`\|\cdot\|_F`$. We claim

```math
\|K\|_F\le \frac{2(\sqrt d+b)\sqrt q}{m}.
```

Expand $`m^2K`$ over ordered site pairs. Pairs from different groups contribute zero by independence.

**Coincident sites.** Each site contributes the matrix with entries $`\mathrm{Tr}(\rho F_a F_c)-r_a r_c`$. The first term is a submatrix of right multiplication by $`\rho`$ in the operator basis obtained by adjoining $`I/\sqrt d`$. Indeed its entry is the inner product of $`F_a`$ with $`F_c\rho`$. On matrix units in an eigenbasis of $`\rho`$, this map multiplies each column by the corresponding eigenvalue. Its squared Frobenius norm is therefore $`d q`$. The rank-one term has norm $`\Delta`$, giving a bound of $`\sqrt{dq}+\Delta`$ per site.

**Distinct sites in one group.** For a group of size $`\ell\ge 2`$, let $`\sigma`$ denote the average marginal over all ordered distinct pairs. Their average contribution has entries

```math
\mathrm{Tr}\big[(\sigma-\rho\otimes\rho)
                    (F_a\otimes F_c)\big].
```

Orthonormality bounds its Frobenius norm by $`\|\sigma-\rho\otimes\rho\|_2`$. By [the shared marginal bound](shareability.md) applied to the permutation average of this group,

```math
\begin{aligned}
\|\sigma-\rho\otimes\rho\|_2
 &\le \|\sigma\|_2+q\\
 &\le \frac{1}{\ell-1}+2\sqrt q .
\end{aligned}
```

Multiplication by $`\ell(\ell-1)`$ bounds the group's contribution by $`\ell+2\ell(\ell-1)\sqrt q`$. The first term is only linear in the group size. Summing and using the triangle inequality now gives

```math
\begin{aligned}
m\|K\|_F
 &\le\sqrt{dq}+\Delta+1+2(b-1)\sqrt q\\
 &\le 2(\sqrt d+b)\sqrt q ,
\end{aligned}
```

where $`1\le\sqrt{dq}`$ and $`\Delta\le\sqrt q`$.

## Variance of the swap average

Write $`X,Y`$ for the centered operators on the left and right, with matrices $`K_L,K_R`$. Completing the basis with $`I/\sqrt d`$ gives the swap identity

```math
S=\frac{I}{d}+\sum_a F_a\otimes F_a .
```

Indeed both sides have trace pairing $`\mathrm{Tr}(AB)`$ against every $`A\otimes B`$. Averaging yields

```math
C-qI=r\cdot X+r\cdot Y+\sum_a X_a Y_a .
```

The sides are in a product state. Each term has expectation zero and every cross product between the three terms has zero expectation in either order, since one side contains a single centered factor. Thus $`\langle C\rangle=q`$. The linear terms have second moments $`r^\top K_L r`$ and $`r^\top K_R r`$. The last term has second moment

```math
\sum_{a,c}(K_L)_{ac}(K_R)_{ac}.
```

Both factors have the same index order. Taking absolute values and using Cauchy–Schwarz, with $`v_J=\|K_J\|_F`$, gives

```math
\mathrm{Var}(C)\le
\Delta(v_L+v_R)+v_L v_R .
```

By the side size guarantee, $`v_J\le 6(\sqrt d+b)\sqrt q/n`$. Since $`\sqrt{1/d+x}/x`$ decreases for $`x\gt 0`$ and $`\Delta\le M`$,

```math
\frac{\sqrt q}{M}
\le\frac{\sqrt{1+4\varepsilon^2}\sqrt d}{4\varepsilon^2}
\le\frac{\sqrt d}{3\varepsilon^2}.
```

It follows that $`v_J/M\le 2(d+b\sqrt d)/(n\varepsilon^2)\le 1/512`$ at the stated sample size. Chebyshev's inequality gives

```math
\begin{aligned}
\Pr\{|C-q|\ge M/4\}
 &\le 16\,\mathrm{Var}(C)/M^2\\
 &\le 16(2/512+1/512^2)\lt 1/12 .
\end{aligned}
```

## Lower bounds with the full partition

We give the tester both the partition and the split. For each construction they are fixed under both hypotheses. For any $`n\ge 2`$ choose side sizes $`\lfloor n/2\rfloor`$ and $`\lceil n/2\rceil`$, which satisfy the size promise. A split requires at least two sites. With full labels alone, one site cannot suffice either, since averaging pure basis alternatives gives the null.

### Independent copies

Use singleton groups. For even $`d`$, [O'Donnell and Wright, Corollary 4.3](../references/RELATED_WORK.md#odonnell2015) give the necessary bound $`n\ge 0.15d/\varepsilon^2`$ for arbitrary collective tests with both errors at most $`1/3`$.

For odd $`d`$, take $`p=d-1`$. From each independent copy of a $`p`$-dimensional state $`\tau`$, produce the direct sum

```math
\frac p d\,\tau\ \oplus\ \frac1d .
```

This channel keeps the embedded input with probability $`p/d`$ and otherwise prepares the extra basis state. It sends the uniform state to $`u`$ and multiplies trace distance from uniform by $`p/d`$. Thus a tester in dimension $`d`$ would work in even dimension $`p`$ at gap $`\varepsilon d/p\le 3/20`$. The necessary bound becomes

```math
n\ge 0.15\left(\frac p d\right)^3
             \frac d{\varepsilon^2}
  \gt \frac d{32\varepsilon^2},
```

using $`p/d\ge 2/3`$.

### Repeated classical labels

On each side separately, form groups of size $`b`$ with one smaller final group if needed. The total number of groups is

```math
g=\lceil m_L/b\rceil+\lceil m_R/b\rceil
\le n/b+2 .
```

Draw one independent label from a distribution $`p`$ on $`d`$ symbols per group. Prepare its basis state at every site in that group. Averaging each label gives a product over groups, with common one-site state $`\mathrm{diag}(p)`$. Any collective test can be simulated from the $`g`$ labels by this preparation followed by the test. It therefore suffices to lower bound classical uniformity testing.

Use [Paninski's paired signs](../references/RELATED_WORK.md#paninski2008). Put $`s=\lfloor d/2\rfloor`$ and $`\alpha=d\varepsilon/s\le 3\varepsilon`$. For independent uniform signs $`z_i`$, set

```math
\begin{aligned}
p_z(2i-1)&=(1+\alpha z_i)/d,\\
p_z(2i)&=(1-\alpha z_i)/d
\end{aligned}
```

for $`1\le i\le s`$, keeping the last symbol uniform if $`d`$ is odd. All probabilities are nonnegative. Every such distribution is at total variation distance $`s\alpha/d=\varepsilon`$ from uniform.

Let $`U`$ be uniform on the alphabet, $`Q=U^{\otimes g}`$, and $`P=\mathbb E_z\,p_z^{\otimes g}`$. The signs are fixed for all groups in any one alternative. For two independent sign vectors $`z,w`$, the one-draw likelihood ratios have inner product under $`U`$ equal to

```math
d\sum_j p_z(j)p_w(j)
=1+\frac{2\alpha^2}d\,z\cdot w .
```

Expanding the squared likelihood ratio under $`Q`$, then using $`1+x\le e^x`$ and independence of the products $`z_i w_i`$, gives

```math
\begin{aligned}
1+\chi^2(P\|Q)
 &=\mathbb E_{z,w}
   \left(1+\frac{2\alpha^2}d z\cdot w\right)^g\\
 &\le \cosh(2g\alpha^2/d)^s\\
 &\le \exp(g^2\alpha^4/d).
\end{aligned}
```

The last step uses $`\cosh x\le e^{x^2/2}`$ and $`2s\le d`$. If $`n\le b\sqrt d/(32\varepsilon^2)`$, even with both rounded groups,

```math
\frac{g\varepsilon^2}{\sqrt d}
\le \frac1{32}+\frac{2}{100\sqrt 2}
\lt \frac1{20}.
```

Hence $`\chi^2(P\|Q)\le e^{81/400}-1\lt 4/9`$. Total variation is at most half the square root of this divergence, strictly below $`1/3`$. A successful test would reject with probability at least $`2/3`$ under $`P`$ and at most $`1/3`$ under $`Q`$, a contradiction.

Taking the maximum of the two necessary bounds proves $`n\ge(d+b\sqrt d)/(64\varepsilon^2)`$. Both bounds apply to every tester knowing only the split as well.
