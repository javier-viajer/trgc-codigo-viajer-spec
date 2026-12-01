"""RT05-A: mathematical regression tests.

Canonical relational operator.
Formula-level verification, not upstream certification.
"""

import numpy as np
import pytest

from convergence.canonical_operator_audit import (
    canonical,
    reference,
    mass,
    perron,
)


N = 24
SEED = 20261201
TOL = 1e-10


def positive_relation(n=N, c0=1.0):
    rng = np.random.default_rng(SEED)

    a = rng.uniform(0.1, 1.0, (n, n))
    r = (a + a.T) / 2.0

    np.fill_diagonal(r, 0.0)

    return r * (c0 / mass(r))


def uniform_relation(n=N, c0=1.0):
    r = np.ones((n, n)) - np.eye(n)

    return r * (c0 / mass(r))


def independent_target(r, g, gamma, c0):
    """Independent edge-based target construction."""

    values, vectors = np.linalg.eigh(r)

    v = vectors[:, np.argmax(values)]

    if v.sum() < 0:
        v = -v

    assert np.all(v > 0)

    n = len(g)

    i, j = np.triu_indices(n, 1)

    weights = (
        g[i] * v[i] * g[j] * v[j]
    ) ** gamma

    weights *= c0 / weights.sum()

    h = np.zeros_like(r)

    h[i, j] = weights
    h[j, i] = weights

    return h


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 5.0])
@pytest.mark.parametrize("mu", [0.0, 0.2, 0.9, 1.0])
@pytest.mark.parametrize("c0", [0.5, 1.0, 3.0])
def test_relational_invariants(gamma, mu, c0):
    r = positive_relation(c0=c0)

    g = np.linspace(1.0, 2.0, N)

    result = canonical(r, g, gamma, mu, c0)

    assert result.shape == (N, N)
    assert np.all(np.isfinite(result))

    np.testing.assert_allclose(
        result,
        result.T,
        atol=TOL,
        rtol=0,
    )

    np.testing.assert_array_equal(
        np.diag(result),
        np.zeros(N),
    )

    assert np.all(
        result[np.triu_indices(N, 1)] > 0
    )

    assert abs(mass(result) - c0) < TOL


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 5.0])
@pytest.mark.parametrize("mu", [0.0, 0.2, 0.9, 1.0])
def test_operator_correspondence(gamma, mu):
    r = positive_relation()

    g = np.linspace(1.0, 2.0, N)

    a = canonical(r, g, gamma, mu, 1.0)

    b = reference(
        r,
        g ** gamma,
        gamma,
        mu,
    )

    np.testing.assert_allclose(
        a, b, atol=TOL, rtol=0
    )


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 5.0])
@pytest.mark.parametrize("mu", [0.2, 0.9, 1.0])
def test_independent_formula(gamma, mu):
    r = positive_relation()

    g = np.linspace(1.0, 2.0, N)

    h = independent_target(
        r, g, gamma, 1.0
    )

    expected = (1.0 - mu) * r + mu * h

    actual = canonical(
        r, g, gamma, mu, 1.0
    )

    np.testing.assert_allclose(
        actual,
        expected,
        atol=TOL,
        rtol=0,
    )


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 5.0])
@pytest.mark.parametrize("mu", [0.0, 0.2, 0.9, 1.0])
def test_uniform_fixed_point(gamma, mu):
    r = uniform_relation()

    result = canonical(
        r,
        np.ones(N),
        gamma,
        mu,
        1.0,
    )

    np.testing.assert_allclose(
        result,
        r,
        atol=TOL,
        rtol=0,
    )


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 5.0])
@pytest.mark.parametrize("mu", [0.2, 0.9, 1.0])
def test_mass_scaling(gamma, mu):
    r = positive_relation()

    g = np.linspace(1.0, 2.0, N)

    scale = 3.7

    a = canonical(
        r, g, gamma, mu, 1.0
    )

    b = canonical(
        scale * r,
        g,
        gamma,
        mu,
        scale,
    )

    np.testing.assert_allclose(
        b,
        scale * a,
        atol=TOL,
        rtol=0,
    )


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 5.0])
def test_global_weight_scaling(gamma):
    r = positive_relation()

    g = np.linspace(1.0, 2.0, N)

    a = canonical(
        r, g, gamma, 0.4, 1.0
    )

    b = canonical(
        r, 2.5 * g, gamma, 0.4, 1.0
    )

    np.testing.assert_allclose(
        a, b, atol=TOL, rtol=0
    )


@pytest.mark.parametrize("n", [4, 6, 12, 24])
def test_perron_eigenvector(n):
    r = positive_relation(n=n)

    v = perron(r)

    rho = np.linalg.eigvalsh(r)[-1]

    assert np.all(v > 0)

    assert abs(np.linalg.norm(v) - 1.0) < TOL

    np.testing.assert_allclose(
        r @ v,
        rho * v,
        atol=TOL,
        rtol=0,
    )


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 5.0])
@pytest.mark.parametrize("mu", [0.2, 0.5, 0.9])
def test_constant_row_sum_contraction(gamma, mu):
    r0 = uniform_relation()

    e = np.zeros((N, N))

    for i, j, sign in [
        (0, 1, 1),
        (2, 3, 1),
        (0, 2, -1),
        (1, 3, -1),
    ]:
        e[i, j] = sign
        e[j, i] = sign

    r = r0 + 0.001 * e

    np.testing.assert_allclose(
        e.sum(axis=1),
        np.zeros(N),
        atol=TOL,
    )

    assert np.all(
        r[np.triu_indices(N, 1)] > 0
    )

    initial = r.copy()

    for steps in range(1, 11):
        r = canonical(
            r,
            np.ones(N),
            gamma,
            mu,
            1.0,
        )

        expected = (
            r0
            + (1.0 - mu) ** steps
            * (initial - r0)
        )

        np.testing.assert_allclose(
            r,
            expected,
            atol=TOL,
            rtol=0,
        )


def test_heterogeneous_negative_control():
    r = uniform_relation()

    g = np.linspace(1.0, 2.0, N)

    result = canonical(
        r, g, 2.0, 0.5, 1.0
    )

    assert np.linalg.norm(result - r) > 1e-6


def test_wrong_weight_mapping_negative_control():
    r = positive_relation()

    g = np.linspace(1.0, 2.0, N)

    gamma = 2.0

    correct = canonical(
        r, g, gamma, 0.5, 1.0
    )

    wrong = reference(
        r, g, gamma, 0.5
    )

    assert np.linalg.norm(
        correct - wrong
    ) > 1e-6


def test_input_not_modified():
    r = positive_relation()
    g = np.linspace(1.0, 2.0, N)

    original_r = r.copy()
    original_g = g.copy()

    canonical(
        r, g, 2.0, 0.5, 1.0
    )

    np.testing.assert_array_equal(
        r, original_r
    )

    np.testing.assert_array_equal(
        g, original_g
    )
