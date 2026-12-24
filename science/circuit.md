# Measuring the average SWAP on one batch

Overlapping swaps can fail to commute. Measuring a random pair would give the correct mean, but the tests need the concentration of the **average operator**. We encode this operator in a unitary and read out one approximate eigenvalue using the same batch throughout.

## Guarantee

Use the [testing model](model.md) with $`n\ge2`$ registers, $`d\ge2`$, $`b\ge1`$, and rational $`0\lt\varepsilon\le1/10`$. Let $`A`$ be the average of the swaps across the trusted split, or the average over all unordered distinct pairs when the partition is hidden. For any input state $`\omega`$, including a mixed or entangled one, the output $`\widehat X`$ admits the following coupling with an ideal spectral measurement. Write $`P_x`$ for the spectral projector of $`A`$ at $`x`$. Then

```math
\begin{aligned}
\Pr(X=x)&=\mathrm{Tr}(P_x\omega),\\
\delta&=\frac{\varepsilon^2}{2d},\\
\Pr(|\widehat X-X|\gt\delta)&\le\frac1{12}.
\end{aligned}
```

This statement concerns the distribution of the readout. It makes no promise about the state left after measurement. In particular, the test does not need to know an eigenbasis or receive a second batch.

## Address preparation and selection

Pad the **address space** of a list of length $`s`$ to $`N_s=2^{\lceil\log_2 s\rceil}`$. Addresses start at zero. Apply Hadamards to two binary addresses to prepare the uniform superposition $`|g\rangle`$ over their joint range. A one-site list uses zero address bits. The selection unitary $`U`$ preserves both addresses. On a valid pair it swaps the two named registers. On every other pair it acts as the identity.

- For the split, wire the two lists using the supplied sides of sizes $`m`$ and $`r=n-m`$, each at least $`n/3`$. A pair is valid when both indices are in their actual lists. The valid fraction is $`\alpha=mr/(N_m N_r)`$.
- For the hidden partition, both addresses use the same list of all $`n`$ sites. A pair is valid when both indices are in range and distinct. Each unordered pair occurs twice. Here $`\alpha=n(n-1)/N_n^2`$.

Both choices give $`\alpha\gt1/4`$. Each actual list fills more than half its address range, and in the hidden case $`n-1\ge N_n/2`$. All supplied registers participate. With $`V|v\rangle=|g\rangle|v\rangle`$, taking the address matrix element averages the selected operations. Thus

```math
\begin{aligned}
U^\dagger&=U,\quad U^2=I,\\
V^\dagger U V&=(1-\alpha)I+\alpha A.
\end{aligned}
```

### A reversible implementation without QRAM

Encode each qudit in $`w=\lceil\log_2 d\rceil`$ qubits. Whole-register swaps preserve this encoding even when $`d`$ is not a power of two. Use all-to-all wiring, ideal one-qubit rotations and two-qubit gates. A controlled swap of two words costs $`O(w)`$ such gates since each bit pair needs one constant-size controlled swap.

Use an extra word $`h`$, initially zero. To exchange it with word $`i`$, regard the padded list as leaves of a binary tree. Unused leaves are zero words. Each subtree uses its leftmost leaf as a representative.

1. Process the tree from the bottom up. At each node, exchange its two child representatives if the address bit for that depth is one. The root uses the most significant bit. After each level the representative holds the word selected within its subtree by the bits processed so far.
2. Exchange the root representative with $`h`$, controlled by a flag.
3. Undo every tree exchange in reverse order.

This conjugates the middle exchange into the flagged transposition $`T_i=(h,i)`$. On the disabled branch the two routing permutations cancel. The tree uses $`N_s-1`$ controlled word swaps in each direction. Reusing an address bit as a control can be done serially.

For a valid pair, apply $`T_i T_j T_i`$. This exchanges the two distinct physical sites and restores $`h`$. In the split case the two indices refer to different lists, even if their numerical values agree. Compute the flag reversibly from validity and the external control bit for a controlled selection. Binary comparisons and conjunctions take $`O(\log n)`$ gates and scratch bits by a carry chain, which is then reversed to clear the scratch.

Since $`N_s\lt 2s`$, the circuit uses $`O(nw)`$ gates per controlled selection and works coherently on superpositions. Every address has a specified action, and all extra words return to zero.

## Why a phase gives the right distribution

Use the reflection and walk

```math
R=2VV^\dagger-I,\qquad W=RU.
```

This is the involution case of [qubitization](../references/RELATED_WORK.md#low2019). To implement $`R`$, conjugate the reflection about the all-zero address by Hadamards. For the controlled version, flip the sign exactly when the control is one and the address after the first Hadamards is nonzero. A reversible OR and its inverse cost $`O(\log n)`$ gates. This choice fixes the sign of the walk even on a controlled branch. The inverse walk uses $`UR`$.

Take an orthonormal eigenbasis of $`A`$. For a basis vector $`v`$ of eigenvalue $`x`$, set

```math
\begin{aligned}
a&=Vv,\qquad c=Ua,\\
z&=1-\alpha+\alpha x.
\end{aligned}
```

The projection of $`c`$ onto the range of $`V`$ is $`za`$. Consequently

```math
Wa=2za-c,\qquad Wc=a.
```

If $`|z|\lt1`$, the two vectors are independent since both have norm one and their inner product is $`z`$. The characteristic polynomial on their span is $`t^2-2zt+1`$. Both eigenphases $`\theta`$ satisfy $`\cos\theta=z`$. At $`z=\pm1`$ we have $`c=za`$, giving the same cosine rule in one dimension.

Spans from different basis vectors are orthogonal. The only cross inner products needing a check are matrix elements of $`V^\dagger U V`$, diagonal in the chosen basis. Controlled powers of $`W`$ preserve these spans. Tracing out the walk registers after the readout therefore removes every cross term between spans, and likewise between orthogonal phase eigenvectors within each span. The resulting output law is a mixture over basis vectors with weights $`\langle v|\omega|v\rangle`$, summing to $`\mathrm{Tr}(P_x\omega)`$ at each $`x`$. We may therefore sample an ideal eigenvalue first and then use the clock distribution conditional on that eigenvalue. It remains to bound the error for either phase.

## Finite phase estimation

Take $`M=2^p`$ to be the smallest power of two at least $`512/\delta`$. In [phase estimation](../references/RELATED_WORK.md#cleve1998), prepare $`p`$ clock qubits with Hadamards. For each clock bit $`j`$ starting at zero, apply $`2^j`$ controlled walks. Apply the inverse Fourier transform modulo $`M`$ to the clock and measure an integer $`0\le y\lt M`$.

For walk eigenvalue $`e^{i\theta}`$, put $`f=\theta/(2\pi)`$. Let $`u_y`$ be the distance from $`Mf`$ to $`y`$ around the circle of circumference $`M`$. The inverse Fourier transform gives clock amplitude

```math
\frac1M\sum_{k=0}^{M-1}e^{2\pi i k(f-y/M)}.
```

When $`u_y\gt0`$, the geometric sum has magnitude at most $`1/(M\sin(\pi u_y/M))`$, hence at most $`1/(2u_y)`$ by the chord bound for sine. At most two grid points satisfy $`j\le u_y\lt j+1`$ for each integer $`j`$. Summing the squared bound and comparing the series with the integral from seven to infinity gives

```math
\Pr(u_y\ge8)\le\frac12\sum_{j=8}^\infty j^{-2}
\le\frac1{14}.
```

On the complementary event, periodicity and the unit Lipschitz constant of cosine give

```math
|\cos(2\pi y/M)-z|\le\frac{16\pi}{M}
\le\frac{\delta}{8}.
```

### Rational readout

Compute a rational approximation $`\widetilde\pi`$ within $`\delta/32`$ of $`\pi`$. For example, use the addition formula

```math
\pi/4=\arctan(1/2)+\arctan(1/3).
```

For each arctangent stop when the next term of its alternating power series has magnitude at most $`\delta/256`$. This gives the stated error after multiplying by four. The argument $`2\widetilde\pi y/M`$ now has error at most $`\delta/16`$ and magnitude below eight. Choose $`k`$ with $`8^k/k!\le\delta/16`$ and evaluate the Maclaurin polynomial for cosine through degree $`k-1`$ at this rational argument. Taylor's remainder bound gives another $`\delta/16`$ of error. Both series need only $`O(p)`$ terms, since their error bounds decrease geometrically after a constant number of terms. Exact rational arithmetic here takes polynomial time in $`p`$ and the input bit lengths.

Call the resulting rational value $`C_y`$. Report

```math
\widehat X=1+\frac{C_y-1}{\alpha}.
```

On the good phase event the total cosine error is at most $`\delta/4`$. Dividing by $`\alpha\gt1/4`$ gives the promised accuracy. The failure probability is at most $`1/14\lt1/12`$.

Reject maximal mixedness when $`\widehat X\gt 1/d+2\varepsilon^2/d`$, using exact rational comparison. To combine the two sources of error, write $`q=\mathrm{Tr}(\rho^2)`$, $`\Delta=q-1/d`$, and $`B=\max(\Delta,4\varepsilon^2/d)`$. At their respective sufficient sample sizes, the [split](split.md) and [hidden](hidden-upper.md) tests both give

```math
\Pr(|X-q|\ge B/4)\le 1/12.
```

Under the null $`\Delta=0`$ and under the alternative $`\Delta\ge4\varepsilon^2/d`$. In either case $`q`$ lies at least $`B/2`$ on the correct side of the threshold. Outside the two failure events, the deviation of the reported value from $`q`$ is less than $`B/4+\delta\le3B/8`$. A union bound gives each decision error at most $`1/12+1/12=1/6`$.

## Resources

The clock uses $`M-1`$ controlled walks on the same registers. The inverse Fourier transform adds $`O(p^2)`$ gates for Hadamards, controlled rotations and bit reversal. Including the input, address preparation, routing and scratch space, the costs are

```math
\begin{aligned}
\text{gates}&=O(Mnw+p^2),\\
\text{qubits}&=O(nw+p).
\end{aligned}
```

Here $`M=O(d/\varepsilon^2)`$ and $`p=O(\log(d/\varepsilon^2))`$. At either sufficient batch size in the [model](model.md), these become $`O(nd\log d/\varepsilon^2)`$ gates and $`O(n\log d)`$ qubits. These counts assume ideal rotations. They do not bound fault-tolerant synthesis cost or circuit depth on a local architecture.
