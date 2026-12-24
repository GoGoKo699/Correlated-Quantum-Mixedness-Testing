# Related work and proof dependencies

The [sample theorem](../science/model.md#sample-theorem) concerns records about independent groups with a common one-site state. The closest distinctions are between product and correlated inputs, and between testing an initial marginal and certifying a conditional state. The comparisons below explain which results enter the proofs. They do not establish exhaustive priority.

[Structured bibliography](references.bib) · [Scientific guide](../science/README.md)

## State testing and pooling

<a id="odonnell2015"></a>

### [Quantum Spectrum Testing](https://arxiv.org/abs/1501.05028)

Ryan O'Donnell, John Wright (2015).

Theorem 4.1 gives the independent-copy upper bound. Corollary 4.3 supplies the necessary bound for even dimensions. The [split proof](../science/split.md#independent-copies) extends it to odd dimensions. The singleton subfamily is hard even when every group is identified.

<a id="badescu2017"></a>

### [Quantum state certification](https://arxiv.org/abs/1708.06002)

Costin Bădescu, Ryan O'Donnell, John Wright (2017).

Collective tests estimate quadratic distances and treat general target states under independent sampling. Here the target is fixed to the maximally mixed state. The main new cost comes from correlations among the specimens themselves.

<a id="depalma2025"></a>

### [Non-iid hypothesis testing: from classical to quantum](https://arxiv.org/abs/2510.06147)

Giacomo De Palma, Marco Fanizza, Connor Mowry, Ryan O'Donnell (2025).

Theorem 2.3 and Section 7 use averaged swaps on a product of potentially different states to test their average marginal. Section 4 raises correlated inputs as a direction for further work. We impose a common marginal but allow entire groups to be entangled. A same-group swap can then be biased even under the null. Our [shareability estimate](../science/shareability.md) controls the fluctuations that remain when a trusted split removes that bias.

<a id="garg2025"></a>

### [Testing with Non-identically Distributed Samples](https://arxiv.org/abs/2311.11194)

Shivam Garg, Chirag Pabbaraju, Kirankumar Shiragur, Gregory Valiant (2025).

Theorem 1.6 and Section 5 show the cost of pooling classical samples when sources have different laws and two samples are taken per source. The [hidden-group argument](../science/hidden-lower.md) keeps every one-site marginal identical and hides the placement of correlated copies. It prices the group cap and accuracy even against a joint quantum measurement.

<a id="fawzi2024"></a>

### [Learning Properties of Quantum States Without the I.I.D. Assumption](https://arxiv.org/abs/2401.16922)

Omar Fawzi, Richard Kueng, Damian Markham, Aadil Oufkir (2024).

Section 4.4.5, Proposition 4.24, treats an independent maximally mixed null and a conditional state remaining after measurements. Here the null can contain correlations and the tested state is the unconditional marginal before the experiment.

<a id="navarro2026"></a>

### [Certifying quantum states without independence assumptions](https://arxiv.org/abs/2606.31913)

Mariana Navarro, Leonardo Zambrano (2026).

This work controls observable averages along an experimental history and on retained systems. We ask a nonlinear question about one unconditional marginal and require independence between groups.

## Tools for the proofs and the circuit

<a id="paninski2008"></a>

### [A Coincidence-Based Test for Uniformity Given Very Sparsely Sampled Discrete Data](https://www.columbia.edu/cu/neurotheory/pdfs/Paninski_2008.pdf)

Liam Paninski (2008).

We use the paired perturbation method from the classical uniformity lower bound. The [repeated-label construction](../science/split.md#repeated-classical-labels) includes its own likelihood calculation, rounding and odd alphabet case.

<a id="harrow2013"></a>

### [The Church of the Symmetric Subspace](https://arxiv.org/abs/1308.6595)

Aram W. Harrow (2013).

Proposition 6 gives the Haar moment as the normalized symmetric projector. The overlap and replacement estimates that control one group hidden among mixed singletons are derived in the [lower bound](../science/hidden-lower.md#one-group-at-unknown-positions).

<a id="low2019"></a>

### [Hamiltonian Simulation by Qubitization](https://arxiv.org/abs/1610.06546)

Guang Hao Low, Isaac L. Chuang (2019).

Qubitization provides the reflection and invariant-subspace method. The [circuit](../science/circuit.md) derives the special case of an involutory selection, with padded addresses and an explicit budget for resolving the decision threshold.

<a id="cleve1998"></a>

### [Quantum Algorithms Revisited](https://arxiv.org/abs/quant-ph/9708016)

Richard Cleve, Artur Ekert, Chiara Macchiavello, Michele Mosca (1998).

Fourier phase estimation produces the clock distribution. Here the input need not be an eigenvector. The proof works conditionally on each walk phase and combines the finite clock tail with a bound on the classical evaluation error.

## Educational source

<a id="watrous2018"></a>

### [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf)

John Watrous (2018).

The [learning guide](../learning/README.md) uses the author's 2018 prepublication copy. Sections 2.1, 2.3, 3.1, 7.1 and 7.2 develop the foundations for states, measurements, binary discrimination, permutations and invariant measures.
