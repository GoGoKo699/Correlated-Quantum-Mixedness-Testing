# What the experiment records

Suppose a device emits registers in groups. A reset separates successive groups. Inside one group a fluctuating field can produce shared classical randomness, or an interaction can leave registers entangled. The laboratory wants to test the state of **one** register. Does it have to preserve the identity of every group?

## Inputs and hypotheses

There are $`n`$ labeled positions of dimension $`d\ge2`$. One batch is supplied. For some fixed partition $`\mathcal P`$ of those positions its state is

```math
\Omega=\bigotimes_{G\in\mathcal P}\Omega_G,
\qquad 1\le |G|\le b .
```

The integer cap $`b\ge1`$ is known. The group states may differ and may be entangled internally. The one-site reduced state at **every** position is exactly the same unknown $`\rho`$. The promise concerns the density operator before measurement. An individual group need not have a permutation symmetry. There is no assumed order of positions inside or between groups.

Write $`u=I/d`$ and $`D(\rho,u)=\|\rho-u\|_1/2`$. For $`0\lt\varepsilon\le1/10`$, distinguish

```math
H_0:\ \rho=u,\qquad
H_1:\ D(\rho,u)\ge\varepsilon .
```

Each error must be at most $`1/3`$ on every allowed instance. The receiver can store all registers and perform an arbitrary joint measurement. No purification, preparation oracle, repeated batch or external record of the underlying random variables is supplied.

## Three ways to label the same data

- **Full labels.** The receiver knows the partition.
- **Trusted split.** Every position is tagged left or right. Each side has at least $`n/3`$ positions. No group crosses the split. The guarantee holds for every such division, with no need to know the groups on either side.
- **Hidden groups.** Only the positions and numerical parameters are given. The measurement must work for every partition. There is no assumption of a random shuffle in the upper bound.

A split can be stored by one bit per register, or by a boundary if each side is stored contiguously. When $`n\ge3b`$, full labels always allow a split. Accumulate whole groups until at least a third of the batch has been taken. The last addition is at most a third, so at least a third remains. Independent random tags on individual specimens need not respect the groups.

## Sample theorem

The worst-case numbers of consumed registers, up to absolute constant factors, are

```math
\begin{aligned}
n_{\mathrm{full}},\ n_{\mathrm{split}}
  &=\Theta\!\left(\frac{d+b\sqrt d}{\varepsilon^2}\right),\\
n_{\mathrm{hidden}}
  &=\Theta\!\left(\frac{bd}{\varepsilon^2}\right).
\end{aligned}
```

The bounds compare tests with the same joint quantum processing power. They hold uniformly over the stated parameters, with split inputs understood for $`n\ge2`$. They count individual registers, including repeats. The lower bound with hidden groups already holds with separable null groups and independent, identically distributed alternatives. The lower bounds use priors over legal fixed instances. Their averages need not themselves be individual instances.

The [split analysis](split.md) includes the full-label lower bound. The [unlabeled test](hidden-upper.md) and [indistinguishability proof](hidden-lower.md) give the second line. The [circuit](circuit.md) implements both decisions at finite resolution.

## From distance to a measured signal

Let $`S_{ij}`$ swap registers $`i,j`$. Write

```math
\begin{aligned}
q&=\mathrm{Tr}\,\rho^2,\\
\Delta&=q-1/d=\|\rho-u\|_2^2,\\
h&=4\varepsilon^2/d,\quad M=\max(\Delta,h).
\end{aligned}
```

Here $`\|\cdot\|_2`$ is the Hilbert–Schmidt norm. Cauchy–Schwarz on the eigenvalues of $`\rho-u`$ gives $`\Delta\ge h`$ under the alternative. Across independent groups the swap expectation is $`q`$ because $`\mathrm{Tr}[S(X\otimes Y)]=\mathrm{Tr}(XY)`$.

Under the null, a pair within a group could be a Bell state. Its swap expectation can equal one, twice the purity of its maximally mixed qubit marginal. This is why deciding which pairs to use matters.

Both tests measure an average of swaps and reject when the readout exceeds $`1/d+h/2`$. With the stated sufficient sample counts, the ideal spectral outcome differs from $`q`$ by less than $`M/4`$ except with probability at most $`1/12`$. The circuit adds at most $`h/8`$ except with probability at most $`1/12`$. Their combined deviation is then below $`M/2`$, the minimum distance to the decision boundary on either hypothesis. A union bound gives error at most $`1/6`$.

## Scope

For $`b=1`$ both laws give ordinary independent-copy testing. For $`b`$ around $`\sqrt d`$, keeping the split still permits the independent-copy rate. Losing it costs a factor of order $`\sqrt d`$. These asymptotic factors do not determine finite-device gains. The experiment assumes a correct split when one is provided, equal marginal states and independence across groups. It does not certify those premises.
