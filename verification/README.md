# Reproducing the finite checks

From the repository root, with Python 3.10 or later, run

```bash
python3 -m pip install -r verification/requirements.txt
python3 -B verification/check.py
```

The checks use NumPy and the standard library. They were run with Python 3.12 and NumPy 2.3.5. No network, external datasets or quantum backend are needed after installation. A mismatch raises an exception. The last numerical error may vary with linear algebra libraries.

| Check | Expected observation |
|---|---|
| [Two groups of two qubits](check.py) | All four cross means are 1/2. The variances differ as in the [worked example](../science/README.md#four-qubits). |
| [One hidden pair](check.py) | For 2 through 7 positions the normalized purity excess is the reciprocal of three times the number of pairs. At three positions the shuffled trace distance is 1/6. A fixed location gives 1/4. |
| [Star inequality](check.py) | 48 seeded complex positive matrices pass for dimensions 2 and 3 and several numbers of leaves. |
| [Replacement estimates](occupancy.py) | Exact integer and rational checks pass for all 351 choices of batch size 2 through 27 and positive cap below the batch size. The sign calculation covers 24 lengths and dimensions 2 through 15. |
| [Routing](walk.py) | 14,970 controlled branches pass for 2 through 16 sites, including padded addresses, equal indices and disabled controls. |
| [Phase readout](walk.py) | For three sites the full clock distribution agrees with the eigenvalue mixture for both splits and the unlabeled test. Maximum absolute difference below $`10^{-12}`$. |

The matrix comparisons use absolute tolerance $`10^{-12}`$. The shuffled-pair calculation builds product states from six Pauli eigenvectors and checks their second moment before comparing against the subset overlap formula. The circuit check uses a 32-outcome clock to compare distributions. The [accuracy theorem](../science/circuit.md#finite-phase-estimation) uses a larger clock selected from the requested tolerance. None of these finite checks replaces the general inequalities or the minimax arguments.

## [A split with a bounded number of crossing registers](../science/extension.md)

Run `python3 verification/check_extension.py` from the repository root with Python 3.11 and the standard library. Successful execution ends without an assertion failure. The finite examples exercise the calculation under the assumptions on the linked page. The general conclusion uses the proof there.
