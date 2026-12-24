"""Reproduce the small joint-state examples and run the two focused suites."""

from itertools import combinations, product
from math import comb

import numpy as np

import occupancy
import walk


def close(actual, predicted):
    np.testing.assert_allclose(actual, predicted, atol=1e-12, rtol=0)


def swap(n, i, j):
    return np.eye(2**n).reshape([2] * (2 * n)).swapaxes(i, j).reshape((2**n,) * 2)


def pair_tests():
    u = np.eye(2) / 2
    v = np.array([1, 0, 0, 1]) / np.sqrt(2)
    singlet = np.array([0, 1, -1, 0]) / np.sqrt(2)
    cross = sum(swap(4, i, j) for i, j in product(range(2), (2, 3))) / 4
    blind = sum(swap(4, i, j) for i, j in combinations(range(4), 2)) / 6
    for state, inside, variance in [
        (np.kron(u, u), 0.5, 3/16),
        (np.diag([0.5, 0, 0, 0.5]), 1, 3/8),
        (np.outer(v, v), 1, 1/2),
        (np.outer(singlet, singlet), -1, 0),
    ]:
        batch = np.kron(state, state)
        close(np.trace(state.reshape(2, 2, 2, 2), axis1=1, axis2=3), u)
        close(np.trace(state @ swap(2, 0, 1)), inside)
        close(np.trace(batch @ cross), 0.5)
        close(np.trace(batch @ cross @ cross) - 0.25, variance)
        close(np.trace(batch @ blind), (1 + inside) / 3)
    print("Four independent two-pair experiments passed.")


def shuffled_pair():
    # Six Pauli eigenstates reproduce the qubit Haar second moment.
    u = np.eye(2) / 2
    paulis = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
              np.diag([1, -1])]
    projectors = [u + sign * p/2 for sign, p in product((-1, 1), paulis)]
    omega = sum(np.kron(p, p) for p in projectors) / 6
    close(omega, (np.eye(4) + swap(2, 0, 1)) / 6)
    for m in range(2, 8):
        terms = []
        for i, j in combinations(range(m), 2):
            terms.append(sum(tensor(
                [p if k in (i, j) else u for k in range(m)]) for p in projectors)/6)
        eta = np.mean(terms, axis=0)
        close(2**m * np.vdot(eta, eta) - 1, 1/(3*comb(m, 2)))
        if m == 3:
            close(sum(abs(np.linalg.eigvalsh(eta) - 1/8))/2, 1/6)
            close(sum(abs(np.linalg.eigvalsh(terms[0]) - 1/8))/2, 1/4)
    print("Shuffled pair checks passed for 2 to 7 positions.")


def tensor(matrices):
    result = np.array([[1]])
    for matrix in matrices:
        result = np.kron(result, matrix)
    return result


def star_tests():
    rng = np.random.default_rng(890)
    for d, k in [(2, 2), (2, 4), (3, 2), (3, 3)]:
        dim = d**(k+1)
        for _ in range(12):
            x = rng.normal(size=(d*d, 3)) + 1j*rng.normal(size=(d*d, 3))
            h = x @ x.conj().T
            h /= np.trace(h)
            r = np.trace(h.reshape([d]*4), axis1=0, axis2=2)
            edge = np.kron(h - np.kron(np.eye(d), r), np.eye(d**(k-1)))
            axes = edge.reshape([d] * (2*k+2))
            total = sum(axes.swapaxes(1, j).swapaxes(k+2, k+1+j).reshape(dim, dim)
                        for j in range(1, k+1))
            if np.linalg.eigvalsh(total)[-1] > np.linalg.eigvalsh(h)[-1] + 1e-12:
                raise AssertionError(("star inequality", d, k))
    print("48 complex positive-operator star tests passed.")


if __name__ == "__main__":
    pair_tests()
    shuffled_pair()
    star_tests()
    occupancy.check()
    walk.check()
