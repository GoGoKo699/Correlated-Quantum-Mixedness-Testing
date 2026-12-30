# Two questions about a single register

Does the register have a maximally mixed marginal? Which other register can serve as an independent comparison? A trusted split answers the second question without reconstructing the preparation history. The sample theorem quantifies how much that answer helps with the first.

## Four qubits

Take two independent pairs, one on each side. Every individual qubit is maximally mixed. For each row prepare the same two-qubit state on both sides. Let $`C`$ average the four swaps across the split and $`A`$ average all six swaps.

| Pair state | Within-pair mean | Mean of $`C`$ | Variance of $`C`$ | Mean of $`A`$ |
|---|---:|---:|---:|---:|
| Two independent mixed qubits | 1/2 | 1/2 | 3/16 | 1/2 |
| Equal mixture of 00 and 11 | 1 | 1/2 | 3/8 | 2/3 |
| Symmetric Bell state $`\Phi^+`$ | 1 | 1/2 | 1/2 | 2/3 |
| Singlet $`\Psi^-`$ | −1 | 1/2 | 0 | 0 |

Here $`\Phi^+=(|00\rangle+|11\rangle)/\sqrt2`$ and $`\Psi^-=(|01\rangle-|10\rangle)/\sqrt2`$. The table compares separate measurement choices on the same input law.

To derive the table, call the pair state $`\tau`$ and the within-pair mean $`f`$. In $`16C^2`$ there are four identical-edge products, eight sharing one endpoint and four disjoint products. The first have expectation one. Tracing out the shared endpoint in the second class inserts the maximally mixed marginal and gives $`f/2`$. The disjoint products exchange the two pairs, up to reversing the order within a pair. Each listed density matrix is invariant under that reversal. Hence

```math
\begin{aligned}
\langle A\rangle&=(1+f)/3,\\
\mathrm{Var}(C)&=(f+\mathrm{Tr}\,\tau^2)/4.
\end{aligned}
```

The split removes bias in every row. The different variances show why unbiasedness alone cannot prove the sample bound. [Run these cases](../verification/README.md) or start with the [learning guide](../learning/README.md).

## Proof route

1. [The model and sample theorem](model.md) fix the common marginal, three records, trace-distance promise and error convention.
2. [The split test](split.md) expands the variance in an operator basis. Its key input is the [shared-pair inequality](shareability.md). Correlations with many partners cannot all mimic a pure entangled pair. Independent-copy hardness and repeated classical labels give the two terms in the converse.
3. [The all-pairs test](hidden-upper.md) counts how many comparisons can involve the same group and controls their effect even when the swaps fail to commute.
4. [The hidden lower bound](hidden-lower.md) starts from independent alternatives. After averaging over their unknown state, repeated labels behave like correlated groups. A trace-distance estimate enforces the size cap without conditioning on every group being small.
5. [The circuit](circuit.md) turns either observable into a decision using coherent routing and finite phase estimation. [Related work](../references/RELATED_WORK.md) identifies the ingredients that are used from earlier papers.

## What the price measures

The ratio of the two sample scales is $`b\sqrt d/(\sqrt d+b)`$, up to absolute factors. Thus the penalty grows like the smaller of $`b`$ and $`\sqrt d`$. The split protects the independent-copy rate through group sizes of order $`\sqrt d`$. Beyond that scale, even known labels cannot make repeated classical data informative at the rate of fresh specimens.

This comparison concerns the worst case over group states. A device with known noise or additional calibration could be easier to test. The one-bit tag is a sufficient record. The theorem does not minimize the number of classical bits needed to describe a useful division.

## [A split with a bounded number of crossing registers](extension.md)

With at most αn registers in crossing groups, the required sample count is Θ((d+b√d+αbd)/ε²) when α ≥ 20ε, with the same upper bound for all α.
