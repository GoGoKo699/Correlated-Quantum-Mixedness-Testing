"""Small circuit checks for science/circuit.md. The clock has 32 outcomes."""

from itertools import combinations, product

import numpy as np


def _layout(n, split):
    """A zero split denotes two addresses into one hidden list."""
    left, right = (split, n - split) if split else (n, n)
    a = 1 << (left - 1).bit_length()
    b = 1 << (right - 1).bit_length()
    return left, right, a, b


def _exchange(words, start, size, index, enabled):
    """Route a word to the root, exchange with the last word, then undo."""
    moves = []
    stride = 1
    while stride < size:
        if index & stride:
            for i in range(start, start + size, 2 * stride):
                moves.append((i, i + stride))
        stride *= 2
    for i, j in moves:
        words[i], words[j] = words[j], words[i]
    if enabled:
        words[start], words[-1] = words[-1], words[start]
    for i, j in reversed(moves):
        words[i], words[j] = words[j], words[i]


def _routing():
    count = 0
    for n in range(2, 17):
        for split in range(n):
            left, right, a, b = _layout(n, split)
            offset = a if split else 0
            for i, j, control in product(range(a), range(b), (0, 1)):
                # Label every padded leaf and the extra word distinctly.
                words = list(range(offset + b + 1))
                expected = words.copy()
                valid = i < left and j < right and (split != 0 or i != j)
                enabled = control and valid
                if enabled:
                    expected[i], expected[offset + j] = expected[offset + j], expected[i]
                _exchange(words, 0, a, i, enabled)
                _exchange(words, offset, b, j, enabled)
                _exchange(words, 0, a, i, enabled)
                if words != expected:
                    raise AssertionError((n, split, i, j, control))
                count += 1
    print(f"Tree routing passed {count} controlled branches for 2 to 16 sites, including padding.")


def _swap(i, j):
    return np.eye(8).reshape((2,) * 6).swapaxes(i, j).reshape(8, 8)


def _spectral():
    rng = np.random.default_rng(151)
    clock = np.arange(32)
    worst = 0.0
    for split in (0, 1, 2):
        left, right, a, b = _layout(3, split)
        # Build the selection from the ordered addresses, including identities.
        blocks = []
        for i, j in product(range(a), range(b)):
            valid = i < left and j < right and (split != 0 or i != j)
            blocks.append(_swap(i, split + j) if valid else np.eye(8))
        select = np.zeros((8 * a * b, 8 * a * b))
        for k, block in enumerate(blocks):
            rows = slice(8 * k, 8 * (k + 1))
            select[rows, rows] = block
        embed = np.tile(np.eye(8), (a * b, 1)) / np.sqrt(a * b)
        walk = (2 * embed @ embed.T - np.eye(len(select))) @ select

        # Fourier transform the walk amplitudes, then trace over all non-clock wires.
        noise = rng.normal(size=(8, 8)) + 1j * rng.normal(size=(8, 8))
        state = noise @ noise.conj().T
        state /= np.trace(state)
        powers = [embed]
        for _ in clock[1:]:
            powers.append(walk @ powers[-1])
        amps = np.fft.fft(powers, axis=0) / len(clock)
        actual = np.einsum("yai,ij,yaj->y", amps, state, amps.conj()).real

        # Independently construct the desired average over unordered pairs.
        pairs = [p for p in combinations(range(3), 2) if not split or p[0] < split <= p[1]]
        average = np.mean([_swap(*pair) for pair in pairs], axis=0)
        x, basis = np.linalg.eigh(average)
        weights = np.diag(basis.conj().T @ state @ basis).real
        alpha = (left * right if split else 3 * 2) / (a * b)
        angles = np.arccos(np.clip(1 - alpha + alpha * x, -1, 1))
        # The real reflection walk puts equal weight on the two conjugate phases.
        expected = np.zeros(len(clock))
        for sign in (-1, 1):
            wave = np.exp(sign * 1j * np.outer(clock, angles))
            fft = np.fft.fft(wave, axis=0) / len(clock)
            expected += (np.abs(fft) ** 2 @ weights) / 2
        np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-12)
        worst = max(worst, np.max(np.abs(actual - expected)))
    print(f"Three-qubit mixed-state clock distributions passed for hidden and both splits. Maximum error {worst:.2e}.")


def check() -> None:
    _routing()
    _spectral()


if __name__ == "__main__":
    check()
