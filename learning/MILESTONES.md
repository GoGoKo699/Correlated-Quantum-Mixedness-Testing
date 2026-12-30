# From one register to the sample cost

The first twelve milestones bring together local states, decisions, symmetry and the preparation record. The next eighteen spend more time on the two separate proofs, since the split needs a bound on compatible pairs while the converse without labels needs an entire collection of legal input states. The circuit and the comparison of costs bring them back together.

[Learning guide and notation](README.md) · [Watrous, The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) · [Theorem](../science/model.md#sample-theorem)

The Watrous pointers give background. Each linked project section gives the argument or example in this model. The map covers the main ideas. Technical estimates and research citations are in the proofs.

## Background and preliminaries

### M01 What can a single register reveal?

Obtain the state of one register by tracing out its companions. Equal reduced states leave the joint state undetermined. This identifies the object the laboratory wants to test.

Starting point · Watrous §§2.1.2–2.1.3 · [Inputs and hypotheses](../science/model.md#inputs-and-hypotheses)

### M02 Where does independence enter?

Factor a batch across preparation groups. Distinguish a cap on group size from a bound on the strength of entanglement. This determines when the expectation of a product factors.

Builds on M01 · Watrous §2.1.2 · [Inputs and hypotheses](../science/model.md#inputs-and-hypotheses)

### M03 What counts as a successful test?

Interpret an acceptance effect as a joint measurement. Separate the worst-case error on each hypothesis from an average under a prior. The same decision criterion will apply to all three records.

Builds on M01 · Watrous §2.3.1 · [Inputs and hypotheses](../science/model.md#inputs-and-hypotheses)

### M04 How does a distance constrain a decision?

Relate half the trace norm of a state difference to the largest probability gap of a measurement event. Extend a uniform error guarantee to mixtures of inputs. This prepares the converse based on two hard mixtures.

Builds on M03 · Watrous §3.1, Thm. 3.4 · [Two mixtures](../science/hidden-lower.md#two-mixtures)

### M05 What does a swap measure?

Use the symmetric and antisymmetric spaces to read a sign. Relate its mean on a product to the overlap of its factors. Independent comparisons turn overlap into purity.

Builds on M02, M03 · Watrous §7.1.1, Prop. 7.1 · [From distance to a measured signal](../science/model.md#from-distance-to-a-measured-signal)

### M06 Why does a Bell pair change the answer?

Compare a symmetric pair with a singlet and independent mixed qubits. All share the same marginal while their swap means differ. This locates a possible bias inside a group.

Builds on M05 · Watrous §7.1.1 · [Four qubits](../science/README.md#four-qubits)

### M07 How large is the purity signal?

Express excess purity as squared Hilbert–Schmidt distance. Bound trace norm by the square root of dimension times that norm. The dimension loss fixes the resolution needed at readout.

Builds on M04, M05 · Watrous §3.1 · [From distance to a measured signal](../science/model.md#from-distance-to-a-measured-signal)

### M08 Which outcome has the relevant variance?

Distinguish the spectral measurement of an average from choosing one swap at random. Expand the square using ordered products. The four-qubit example shows what remains after removing bias.

Builds on M03, M06 · Watrous §2.3.1 · [Four qubits](../science/README.md#four-qubits)

### M09 How can a matrix encode fluctuations?

Expand traceless deviations in an orthonormal operator basis. Identify the ordered second moments of centered observables and why they may be complex. This lets the split proof handle noncommuting operators.

Builds on M07, M08 · Watrous §2.1.2 · [Ordered second moments on one side](../science/split.md#ordered-second-moments-on-one-side)

### M10 What does averaging over permutations preserve?

Identify the one-site marginal and the averaged ordered pair of a shuffled group. Distinguish permutation invariance from support on the symmetric subspace. The averaged pair has a common extension to many partners.

Builds on M02, M05 · Watrous §7.1.1 · [Applying the inequality](../science/shareability.md#applying-the-inequality)

### M11 What is random in a Haar moment?

Distinguish repeating one random vector from drawing a fresh vector per site. Identify the symmetric projector in the former average. A shared draw produces a separable group with a mixed marginal.

Builds on M05, M10 · Watrous §7.2.1 · [Dimensions at least 16](../science/hidden-lower.md#dimensions-at-least-16)

### M12 Which information reaches the receiver?

Reconstruct the three experiments with the same marginal, hypothesis gap and joint processing power. Identify which comparisons are certified independent by each record. The physical promise and measurement criterion now define a sample problem.

Builds on M02, M04, M07, M08, M10, M11 · Watrous §2.3.1 · [Three ways to label the same data](../science/model.md#three-ways-to-label-the-same-data)

## Narrative and innovation

### M13 How little information makes comparisons unbiased?

Build a balanced split from full labels at the sufficient sample size. Explain why arbitrary random tags on individual sites can fail. The known division gives a usable observable without identifying groups.

Builds on M12 · Watrous §2.1.2 · [Test and guarantee](../science/split.md#test-and-guarantee)

### M14 Why restrict the average pair?

Relate a group of a given size to a star with one fewer leaves. A central site must be compatible with all its partners at once. This identifies a constraint missed by bounding each pair separately.

Builds on M10, M13 · Watrous §7.1.1 · [A bound for shared marginals](../science/shareability.md#a-bound-for-shared-marginals)

### M15 How are overlapping interactions bounded?

Factor a positive interaction, assemble the row of copies and charge each off-diagonal Gram term to reduced operators on the other leaves. The Gram bound separates one large eigenvalue from many local contributions.

Builds on M09, M14 · Watrous §2.1.2 · [Bounding the gram matrix](../science/shareability.md#bounding-the-gram-matrix)

### M16 Why does the bound work on the original space?

Follow the spectral projections through the row operator. Use the resulting star inequality with the shared density operator to bound its Hilbert–Schmidt norm. The inverse leaf count offsets the number of pairs in one group.

Builds on M15 · Watrous §2.1.2 · [Transferring the bound to the output](../science/shareability.md#transferring-the-bound-to-the-output)

### M17 How large are the fluctuations on one side?

Separate coincident, distinct same-group and independent sites. Track the square root of dimension from multiplication by the marginal and the group cap from shared pairs. This produces a common bound for the two ordered moment matrices.

Builds on M09, M16 · Watrous §2.1.2 · [Ordered second moments on one side](../science/split.md#ordered-second-moments-on-one-side)

### M18 Why does a single cross measurement concentrate?

Separate linear fluctuations from the bilinear product of the two independent sides. Compare their variance with the squared distance to threshold under each hypothesis. This establishes sufficiency with the trusted split.

Builds on M07, M13, M17 · Watrous §2.3.1 · [Variance of the swap average](../science/split.md#variance-of-the-swap-average)

### M19 Why are two sample costs unavoidable?

Use the independent spectrum-testing obstruction and a diagonal source that repeats a classical label. Track rounding and the unused coordinate in odd dimensions. Even the full partition cannot remove either term.

Builds on M04, M12, M18 · Watrous §3.1 · [Lower bounds with the full partition](../science/split.md#lower-bounds-with-the-full-partition)

### M20 What if no comparison is certified?

Count the fraction of ordered pairs in the same group. Bound their total operator contribution relative to the purity threshold. This explains the larger sufficient scale for the all-pairs observable.

Builds on M06, M07, M12 · Watrous §2.3.1 · [Same group pairs](../science/hidden-upper.md#same-group-pairs)

### M21 How do the remaining swaps fluctuate?

Classify two comparisons by shared groups. Explain cancellation for disjoint groups and control the overlap terms without assuming commuting swaps. The bias and fluctuation estimates jointly justify the unlabeled test.

Builds on M08, M20 · Watrous §2.3.1 · [Distinct group pairs](../science/hidden-upper.md#distinct-group-pairs)

### M22 Could a better measurement undo the loss?

Expand independent copies of a random marginal into repeated labels. Keep conditioning on the alternative separate from averaging the group factors. The comparison now applies to every joint measurement.

Builds on M04, M11, M21 · Watrous §3.1, Thm. 3.4 · [Two mixtures](../science/hidden-lower.md#two-mixtures)

### M23 How much does hiding a pair help?

Compute normalized purity by intersecting two random subsets. Explain why zero or one common site contributes no excess. An unknown position makes a single replacement cheaper.

Builds on M10, M11, M22 · Watrous §7.1.1 · [One group at unknown positions](../science/hidden-lower.md#one-group-at-unknown-positions)

### M24 How can every group obey the cap?

Replace large groups successively in shuffled averages. Explain why the same original mixed singletons can enter each comparison. The new mixture has only allowed null instances.

Builds on M22, M23 · Watrous §2.1.2 · [Replacing all oversized groups](../science/hidden-lower.md#replacing-all-oversized-groups)

### M25 Why does the total replacement cost stay small?

Condition on one label count, bound the reciprocal pool size and remove two marked successes from a binomial tail. This avoids requiring all occupancies to be small simultaneously.

Builds on M24 · Watrous §3.1 · [Replacing all oversized groups](../science/hidden-lower.md#replacing-all-oversized-groups)

### M26 How can the alternative be far in high dimension?

Use a span measurement for a small sample of vectors and second and fourth moments for a larger one. Relate the moment estimates to trace distance. The Haar construction supplies both the signal and the overlap bound.

Builds on M07, M11, M25 · Watrous §7.2.1 · [Dimensions at least 16](../science/hidden-lower.md#dimensions-at-least-16)

### M27 What covers the smallest dimensions?

Use balanced diagonal signs and bound the chance that they nearly cancel. Combine the two dimension regimes with the mixture comparison. This completes the lower bound for hidden groups, including separable nulls.

Builds on M04, M25, M26 · Watrous §3.1 · [Dimensions 2 through 15](../science/hidden-lower.md#dimensions-2-through-15)

### M28 How is the average encoded in a circuit?

Prepare coherent addresses and route a selected pair reversibly. Track equal indices, padding and uncomputation. Both tests use the same physical batch without an oracle for its state.

Builds on M08, M18, M21 · Watrous §2.3.1 · [Address preparation and selection](../science/circuit.md#address-preparation-and-selection)

### M29 Why does finite precision suffice?

Relate each eigenvalue to one or two phases with a common cosine, including the endpoints. Combine finite-clock tails with the statistical margin and count gates and workspace. The decision survives approximate readout in the specified gate model.

Builds on M07, M28 · Watrous §2.3.1 · [Finite phase estimation](../science/circuit.md#finite-phase-estimation)

### M30 What is the value of the preparation record?

Compare both matching laws through the crossover at the square root of dimension. Separate register savings from circuit cost, record compression and verification of the source promise. This explains when keeping only a trusted division preserves all the sample savings of full labels.

Builds on M19, M21, M27, M29 · Watrous §3.1 · [What the price measures](../science/README.md#what-the-price-measures)

## Apply the final milestone

Take eight sites and put sites 0 and 4 in one group across a four-four split. Average the red-left and blue-right mask over group colors and compare with independent site coloring. Trace how replacing a quarter of the active-label probability by a general weight changes both the marginal gap and the cap correction.

[Compare with the derivation](../science/extension.md) · [Reproduce a finite case](../verification/check_extension.py)
