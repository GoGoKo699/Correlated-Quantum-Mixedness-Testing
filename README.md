# Correlated quantum mixedness testing

**Which preparation records are worth keeping?** A laboratory wants to know whether each register is maximally mixed. It can lose the individual group labels without paying a sample penalty, provided it remembers a balanced division into two sides that no group crosses. Losing even that division can cost a factor of $`\sqrt d`$.

The source supplies $`n`$ registers of dimension $`d`$ with the same marginal $`\rho`$. Groups of at most $`b`$ registers are independent of each other. Within a group the registers can be arbitrarily correlated, including entangled. The receiver may measure the entire batch together.

## If some groups cross the split

Keep a balanced split, and let at most a fraction α of all registers belong to groups touching both sides. The crossing groups are hidden. For **α at least 20ε**, the sample cost has order **(d + b√d + αbd)/ε²**. The same upper bound holds at every smaller α. At α = 0 the trusted-split theorem applies.

The [crossing-group proof](science/extension.md) bounds the fluctuation of the same cross-side SWAP measurement and constructs legal nulls with a hard contamination cap. The [finite check](verification/check_extension.py) tests the group coloring argument and the cap correction.

## How many registers are needed?

Test $`\rho=I/d`$ against trace distance at least $`\varepsilon`$ from $`I/d`$, with each error at most one third. Trace distance is half the trace norm of the difference. For $`d\ge2`$ and $`0\lt\varepsilon\le1/10`$, the [sample theorem](science/model.md#sample-theorem) gives matching bounds up to absolute factors.

| Available record | Worst-case registers |
|---|---:|
| Full group labels | $`\Theta((d+b\sqrt d)/\varepsilon^2)`$ |
| [Trusted split](science/split.md), each side at least one third | $`\Theta((d+b\sqrt d)/\varepsilon^2)`$ |
| [No group information](science/hidden-upper.md) | $`\Theta(bd/\varepsilon^2)`$ |

For example, at dimension 256 and group cap 16 the two terms in the split formula are both 256. The corresponding numerator without records is 4096. These numbers illustrate the scaling. They are not calibrated shot counts.

## Why the split matters

The symmetric Bell pair $`\lvert\Phi^+\rangle`$ has maximally mixed qubits, yet swapping its two halves gives the outcome $`+1`$ with certainty. Swapping qubits from **independent** pairs has expectation $`1/2`$. The split tells the receiver which comparisons always have the second interpretation.

1. With the split, measure the average SWAP across the two sides. A [bound on shared pair purity](science/shareability.md) controls the fluctuations even when individual pairs are entangled.
2. Without the split, measure the average over all distinct pairs. Same-group comparisons can bias it. The [lower bound](science/hidden-lower.md) shows why even an unrestricted measurement must pay for the missing record. A mixture of independent alternatives can closely resemble a mixture of legal, separable null batches.
3. The [readout circuit](science/circuit.md) measures one approximate eigenvalue of the average. It uses $`O(nd\log d/\varepsilon^2)`$ gates and $`O(n\log d)`$ qubits at the sufficient sample sizes with all-to-all wiring and ideal rotations. It needs no preparation oracle.

The guarantees require equal one-site marginals and independence between groups. The [crossing-group analysis](science/extension.md) covers a specified contamination cap. Arbitrary correlated streams remain outside the model.

## Reading and reproduction

- [Scientific guide](science/README.md) connects the two experiments and their proofs.
- [Learning guide](learning/README.md) and [30 milestones](learning/MILESTONES.md) trace the argument from a single swap to the converse.
- [Related work](references/RELATED_WORK.md) separates earlier testing results from the group model.
- [Verification](verification/README.md) describes finite examples, exact calculations and their limits. Run `python3 verification/check.py` after installing `verification/requirements.txt`.
- [Topic index](llms.txt) points to the authoritative files.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
