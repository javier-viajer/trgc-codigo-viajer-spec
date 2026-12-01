"""RT05-C: Lyapunov, equilibria and stability.

Reference autonomous relational dynamics.

Numerical regression tests do not replace mathematical
proofs or interval certificates.

Episode 44 and historical implementations remain unchanged.
"""

from __future__ import annotations

import itertools

import numpy as np
import pytest

from convergence.canonical_operator_audit import (
    canonical,
    mass,
)

from convergence.higher_support_audit import (
    audit as support_audit,
    branches,
    critical,
)

from convergence.canonical_stability_audit import scan


SEED = 20261201
TOL = 1e-10


def edge_matrix(x, n):
    i, j = np.triu_indices(n, 1)

    r = np.zeros((n, n))

    r[i, j] = x
    r[j, i] = x

    return r


def edge_vector(r):
    return r[np.triu_indices(len(r), 1)]


def uniform_matrix(n):
    r = np.ones((n, n)) - np.eye(n)

    return r / mass(r)


def lyapunov(r, g, gamma):
    """Weighted spectral Lyapunov function."""

    i, j = np.triu_indices(len(g), 1)

    q = 1.0 + 1.0 / gamma

    norm = np.sum(
        r[i, j] ** q / (g[i] * g[j])
    ) ** (1.0 / q)

    rho = np.linalg.eigvalsh(r)[-1]

    return float(rho / norm)


def tangent_jacobian(r, g, gamma, mu, h=1e-6):
    """Centered derivative on the unit-mass simplex."""

    x = edge_vector(r)
    count = len(x)

    basis = np.eye(count)

    def evaluate(y):
        return edge_vector(
            canonical(
                edge_matrix(y, len(g)),
                g,
                gamma,
                mu,
                1.0,
            )
        )

    columns = []

    for k in range(count - 1):
        d = basis[k] - basis[-1]

        column = (
            evaluate(x + h * d)
            - evaluate(x - h * d)
        ) / (2.0 * h)

        columns.append(column[:-1])

    return np.column_stack(columns)


# C01: Lyapunov monotonicity


@pytest.mark.parametrize("n", [3, 6, 24])
@pytest.mark.parametrize("gamma", [0.5, 1.0, 1.5, 3.0, 4.0])
@pytest.mark.parametrize("mu", [0.2, 0.7, 1.0])
@pytest.mark.parametrize("heterogeneous", [False, True])
def test_lyapunov_monotonicity(
    n, gamma, mu, heterogeneous
):
    rng = np.random.default_rng(SEED)

    g = (
        np.linspace(1.0, 1.5, n)
        if heterogeneous
        else np.ones(n)
    )

    count = n * (n - 1) // 2

    for concentration in [0.2, 1.0, 10.0]:
        x = rng.dirichlet(
            np.full(count, concentration)
        )

        r = edge_matrix(x, n)

        for _ in range(10):
            updated = canonical(
                r, g, gamma, mu, 1.0
            )

            before = lyapunov(r, g, gamma)
            after = lyapunov(updated, g, gamma)

            assert after >= before - 1e-12

            assert abs(
                mass(updated) - 1.0
            ) < TOL

            assert np.all(np.isfinite(updated))
            assert np.all(updated >= 0.0)

            r = updated


# C02: Strictness and negative controls


@pytest.mark.parametrize("gamma", [0.5, 1.0, 1.5, 3.0])
@pytest.mark.parametrize("mu", [0.2, 1.0])
def test_strict_lyapunov_increase(gamma, mu):
    r = edge_matrix(
        np.array([0.5, 0.3, 0.2]),
        3,
    )

    g = np.ones(3)

    updated = canonical(
        r, g, gamma, mu, 1.0
    )

    assert np.linalg.norm(updated - r) > 1e-8

    assert lyapunov(
        updated, g, gamma
    ) > lyapunov(
        r, g, gamma
    ) + 1e-12


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 4.0])
def test_lyapunov_constant_at_equilibrium(gamma):
    r = uniform_matrix(6)
    g = np.ones(6)

    updated = canonical(
        r, g, gamma, 0.5, 1.0
    )

    np.testing.assert_allclose(
        updated, r, atol=TOL, rtol=0
    )

    assert abs(
        lyapunov(updated, g, gamma)
        - lyapunov(r, g, gamma)
    ) < TOL


def test_reverse_update_negative_control():
    r = edge_matrix(
        np.array([0.5, 0.3, 0.2]),
        3,
    )

    g = np.ones(3)
    gamma = 1.5

    target = canonical(
        r, g, gamma, 1.0, 1.0
    )

    reverse = r - 0.1 * (target - r)

    assert np.all(
        edge_vector(reverse) > 0
    )

    assert lyapunov(
        reverse, g, gamma
    ) < lyapunov(
        r, g, gamma
    )


# C03: Reduced-support equilibria


@pytest.mark.parametrize("m", [2, 3, 4, 6, 12, 24])
@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0, 4.0])
def test_uniform_support_equilibrium(m, gamma):
    r = np.zeros((24, 24))

    r[:m, :m] = uniform_matrix(m)

    updated = canonical(
        r,
        np.ones(24),
        gamma,
        0.2,
        1.0,
    )

    np.testing.assert_allclose(
        updated, r, atol=TOL, rtol=0
    )


@pytest.mark.parametrize("gamma", [1.0, 2.0, 4.0])
def test_all_single_edge_equilibria(gamma):
    g = np.linspace(1.0, 2.0, 24)

    for i, j in itertools.combinations(
        range(24), 2
    ):
        r = np.zeros((24, 24))

        r[i, j] = 1.0
        r[j, i] = 1.0

        updated = canonical(
            r, g, gamma, 0.5, 1.0
        )

        np.testing.assert_allclose(
            updated, r, atol=TOL, rtol=0
        )


# C04: Homogeneous internal stability


@pytest.mark.parametrize("m", [3, 4, 6, 12])
@pytest.mark.parametrize("gamma", [0.8, 1.5, 2.5, 4.0])
@pytest.mark.parametrize("mu", [0.2, 0.8])
def test_homogeneous_spectrum(m, gamma, mu):
    r = uniform_matrix(m)
    g = np.ones(m)

    jacobian = tangent_jacobian(
        r, g, gamma, mu
    )

    actual = np.linalg.eigvals(jacobian)

    edge_count = m * (m - 1) // 2

    longitudinal = (
        1.0 - mu
        + mu * gamma * (m - 2) / m
    )

    expected = np.sort(np.r_[
        np.full(m - 1, longitudinal),
        np.full(edge_count - m, 1.0 - mu),
    ])

    assert np.max(
        np.abs(actual.imag)
    ) < 1e-6

    np.testing.assert_allclose(
        np.sort(actual.real),
        expected,
        atol=1e-6,
        rtol=0,
    )


# C05: Critical thresholds


@pytest.mark.parametrize("m", [3, 4, 6, 12])
def test_homogeneous_critical_threshold(m):
    gamma_critical = m / (m - 2)

    r = uniform_matrix(m)
    g = np.ones(m)

    def radius(gamma):
        jacobian = tangent_jacobian(
            r, g, gamma, 0.2
        )

        return float(np.max(np.abs(
            np.linalg.eigvals(jacobian)
        )))

    below = radius(
        gamma_critical - 0.01
    )

    critical_value = radius(
        gamma_critical
    )

    above = radius(
        gamma_critical + 0.01
    )

    assert below < 1.0 - 1e-5

    assert abs(
        critical_value - 1.0
    ) < 1e-6

    assert above > 1.0 + 1e-5


# C06: Heterogeneous equilibria


@pytest.mark.parametrize(
    "weights,expected_roots",
    [
        ([1.0, 1.0, 1.0], 4),
        ([1.0, 1.1, 1.2], 4),
        ([1.0, 1.0, 1.1, 1.1], 9),
    ],
)
def test_higher_support_branches(
    weights, expected_roots
):
    g = np.asarray(weights)
    gamma = 1.5

    solutions = branches(g, gamma)

    assert len(solutions) == expected_roots

    for p in solutions:
        assert np.all(p > 0)
        assert np.all(p < 1)

        assert abs(p.sum() - 1.0) < 1e-9

        alpha = (gamma - 1.0) / (
            gamma + 1.0
        )

        values = (
            g ** (
                2.0 * gamma / (gamma + 1.0)
            )
            * p ** alpha
            * (1.0 - p)
        )

        np.testing.assert_allclose(
            values,
            np.full(len(p), values[0]),
            atol=1e-9,
            rtol=0,
        )

        result, _, _ = support_audit(
            p, g, gamma
        )

        assert result["fixed_residual"] < 1e-9
        assert result["spectral_error"] < 1e-6


def test_heterogeneous_critical_point():
    result = critical()

    assert abs(
        result["gamma"] - 1.5655641967
    ) < 1e-7

    assert result[
        "equation_residual"
    ] < 1e-8

    assert result[
        "fixed_residual"
    ] < 1e-8

    assert result[
        "spectral_error"
    ] < 1e-6

    assert abs(result["A"]) > 1e-3
    assert abs(result["B"]) > 1e-3

    assert abs(
        result["radius"] - 1.0
    ) < 1e-6


@pytest.mark.parametrize(
    "strata",
    [(1, 2, 3), (2, 2, 3), (1, 2, 3, 4)],
)
def test_sampled_stability_scan(strata):
    result = scan(
        strata, 0.05, 1.5
    )

    assert result["roots"]

    for root in result["roots"]:
        assert root["residual"] <= 1e-8

        p = np.asarray(root["p"])

        assert np.all(p > 0)
        assert abs(p.sum() - 1.0) < 1e-9

        radius = root["radius"]

        if root["status"] == "stable":
            assert radius < 1.0 - 1e-7

        elif root["status"] == "unstable":
            assert radius > 1.0 + 1e-7

        else:
            assert abs(radius - 1.0) <= 1e-7


# C07: Non-universal attraction


@pytest.mark.parametrize("gamma", [1.5, 2.0, 4.0])
@pytest.mark.parametrize("edge", [(0, 1), (12, 13), (22, 23)])
def test_distinct_local_attraction(gamma, edge):
    n = 24

    g = np.ones(n)

    target = np.zeros((n, n))

    i, j = edge

    target[i, j] = 1.0
    target[j, i] = 1.0

    epsilon = 1e-6

    r = (
        (1.0 - epsilon) * target
        + epsilon * uniform_matrix(n)
    )

    initial_outside_mass = (
        1.0 - r[i, j]
    )

    for _ in range(40):
        r = canonical(
            r, g, gamma, 0.5, 1.0
        )

    final_outside_mass = (
        1.0 - r[i, j]
    )

    assert final_outside_mass < (
        0.01 * initial_outside_mass
    )

    assert abs(mass(r) - 1.0) < TOL


def test_multiple_distinct_equilibria():
    g = np.ones(24)

    first = np.zeros((24, 24))
    second = np.zeros((24, 24))

    first[0, 1] = first[1, 0] = 1.0

    second[2, 3] = second[3, 2] = 1.0

    assert not np.array_equal(
        first, second
    )

    for r in [first, second]:
        np.testing.assert_allclose(
            canonical(r, g, 2.0, 0.5, 1.0),
            r,
            atol=TOL,
            rtol=0,
        )


def test_nonunique_perron_selection():
    n = 24

    r = np.zeros((n, n))

    r[0, 1] = r[1, 0] = 0.5
    r[2, 3] = r[3, 2] = 0.5

    eigenvalues = np.linalg.eigvalsh(r)

    assert abs(
        eigenvalues[-1] - eigenvalues[-2]
    ) < TOL

    g = np.ones(n)

    i, j = np.triu_indices(n, 1)

    for gamma in [0.5, 1.0, 3.0, 4.0]:
        for theta in np.linspace(
            0.0, np.pi / 2.0, 11
        ):
            v = np.zeros(n)

            v[:2] = (
                np.cos(theta) / np.sqrt(2)
            )

            v[2:4] = (
                np.sin(theta) / np.sqrt(2)
            )

            np.testing.assert_allclose(
                r @ v,
                0.5 * v,
                atol=TOL,
                rtol=0,
            )

            weights = (
                g[i] * g[j] * v[i] * v[j]
            ) ** gamma

            weights /= weights.sum()

            h = edge_matrix(weights, n)

            updated = 0.8 * r + 0.2 * h

            assert lyapunov(
                updated, g, gamma
            ) >= lyapunov(
                r, g, gamma
            ) - 1e-12
