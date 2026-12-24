# Purity of a pair shared by many sites

The [split test](split.md) needs to control the **average** two-site state in each group. An individual pair could be pure even with maximally mixed marginals. The average has extra structure because the same joint state realizes it on many pairs. All spaces below are finite dimensional.

## A bound for shared marginals

Suppose a state on $`A B_1\cdots B_k`$ has the same marginal $`\sigma`$ on every $`A B_j`$, where the $`B_j`$ are copies of $`B`$ and $`k\ge 1`$. Write $`\rho=\mathrm{Tr}_A\sigma`$ and $`q=\mathrm{Tr}\,\rho^2`$. We will prove

```math
\|\sigma\|_2\le \sqrt q+\frac1k .
```

Here $`\|\cdot\|_2`$ denotes the Hilbert–Schmidt norm. The extension need only have these marginals. In particular, its support may extend outside the symmetric subspace.

## An operator inequality on a star

Take any positive semidefinite operator $`H`$ on $`AB`$. Put $`R=\mathrm{Tr}_A H`$ and $`\lambda=\|H\|_\infty`$. Denote the copies acting on $`A B_j`$ and $`B_j`$ by $`H_j`$ and $`R_j`$, with identities on untouched factors. Our claim is

```math
\sum_{j=1}^k H_j\le
D=\lambda I+\sum_{j=1}^k R_j .
```

The claim is immediate for $`H=0`$. Otherwise factor $`H=VV^\dagger`$ with $`V`$ mapping an auxiliary space $`F`$ into $`AB`$. Write its entries as $`V_{tu,a}=M_a(t,u)`$, where $`t`$ indexes $`A`$ and $`u`$ indexes $`B`$. A superscript star on a scalar denotes complex conjugation. Thus

```math
R_{uv}=\sum_{t,a} M_a(t,u)M_a(t,v)^{*} .
```

Let $`V_i`$ act by $`V`$ from $`F`$ to $`A B_i`$, carrying the other $`B`$ factors through unchanged. Assemble these maps into a row $`W=[V_1\ \cdots\ V_k]`$. Its domain is the direct sum of their domains and $`WW^\dagger=\sum_i H_i`$.

### Bounding the Gram matrix

On summand $`i`$, set $`E_i=\lambda I+\sum_{j\ne i}R_j`$. We first show

```math
W^\dagger W\le E=\bigoplus_i E_i .
```

The diagonal blocks are bounded by $`\lambda I`$ since $`\|V^\dagger V\|_\infty=\lambda`$. For $`i\ne j`$, take vectors $`x,y`$ from summands $`i,j`$, respectively. We claim

```math
|\langle V_i x,V_j y\rangle|^2
\le \langle x,R_j x\rangle
    \langle y,R_i y\rangle .
```

To see this, index the untouched factors outside $`B_i,B_j`$ jointly by $`s`$. Write the coordinates of $`x`$ as $`x_{avs}`$ with $`v`$ indexing $`B_j`$, and those of $`y`$ as $`y_{cus}`$ with $`u`$ indexing $`B_i`$. Define

```math
\begin{aligned}
X_{tacs}&=\sum_vx_{avs}^{*}M_c(t,v),\\
Y_{tacs}&=\sum_uy_{cus}^{*}M_a(t,u).
\end{aligned}
```

Expanding the inner product gives $`\sum_{t,a,c,s}X_{tacs}Y_{tacs}^{*}`$. The formula for $`R`$ gives $`\sum|X|^2=\langle x,R_j x\rangle`$ and $`\sum|Y|^2=\langle y,R_i y\rangle`$. Cauchy–Schwarz proves the claim. In the quadratic form of the Gram matrix, the two cross terms for this unordered pair therefore cost at most

```math
\langle x,R_j x\rangle+\langle y,R_i y\rangle .
```

Summing over pairs proves the bound by $`E`$.

### Transferring the bound to the output

The Gram bound makes $`T=E^{-1/2}W^\dagger`$ a contraction since $`TT^\dagger\le I`$. The inverse exists because $`\lambda\gt 0`$. To retain the dependence on the individual $`R_j`$, let $`P_t`$ and $`Q_t`$ be the spectral projections of $`D`$ and $`E`$ onto $`[t,\infty)`$.

On summand $`i`$, the map $`V_i`$ preserves each joint eigenspace of the untouched $`R_j`$ for $`j\ne i`$. An eigenvalue of $`E_i`$ on that space is $`\lambda`$ plus the sum of those eigenvalues. The output operator $`D`$ adds the positive term $`R_i`$ there. Consequently

```math
P_tWQ_t=WQ_t,\qquad Q_t T=Q_t T P_t .
```

The second identity uses the adjoint of the first and commutation of $`Q_t`$ with $`E^{-1/2}`$. Integrate the spectral projections, using $`\int_0^\infty Q_t\,dt=E`$ and the analogous identity for $`D`$. For every output vector $`z`$,

```math
\begin{aligned}
\|W^\dagger z\|^2
 &=\|E^{1/2}Tz\|^2\\
 &=\int_0^\infty\|Q_t T P_t z\|^2\,dt\\
 &\le\int_0^\infty\|P_t z\|^2\,dt\\
 &=\langle z,Dz\rangle .
\end{aligned}
```

This proves $`WW^\dagger\le D`$.

## Applying the inequality

Take $`H=\sigma`$ and evaluate the star inequality in the extension. Each $`H_j`$ contributes $`\mathrm{Tr}\,\sigma^2`$, and each $`R_j`$ contributes $`q`$. With $`x=\|\sigma\|_2`$ we get

```math
kx^2\le\|\sigma\|_\infty+kq\le x+kq .
```

If $`x\gt\sqrt q`$, divide $`(x-\sqrt q)(x+\sqrt q)\le x/k`$ by $`x+\sqrt q`$ to obtain the asserted bound. The other case is immediate.

For a group of $`\ell\ge 2`$ sites in the [model](model.md), average its state over all site permutations. Every ordered pair now has the original average ordered distinct-pair marginal, and each site still has state $`\rho`$. Taking the first site as $`A`$ gives the required extension with $`k=\ell-1`$. This averaging is only an identity for the sum of pair contributions in the proof.
