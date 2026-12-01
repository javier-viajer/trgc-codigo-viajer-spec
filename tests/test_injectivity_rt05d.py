"""RT05-D: injectivity and recoverability.

Tests of the autonomous relational reference operator.

Numerical regression is distinguished from rigorous
interval certification and global injectivity.

Historical implementations remain unchanged.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pytest

from scipy.linalg import null_space
from scipy.optimize import brentq, root


ROOT = Path(__file__).resolve().parents[1]
CONVERGENCE = ROOT / "convergence"

sys.path.insert(0, str(CONVERGENCE))

from convergence.canonical_operator_audit import canonical
from injectivity_closure_audit import calc
from injectivity_certification import reduced, check


SEED = 20261201
TOL = 1e-10


def matrix(r, n):
    i, j = np.triu_indices(n, 1)

    result = np.zeros((n, n))

    result[i, j] = r
    result[j, i] = r

    return result


def vector(r):
    return r[np.triu_indices(len(r), 1)]


def sample(n):
    rng = np.random.default_rng(SEED + n)

    m = n * (n - 1) // 2

    values = rng.uniform(0.5, 1.5, m)

    return values / values.sum()


def tangent(n):
    m = n * (n - 1) // 2

    return null_space(np.ones((1, m)))


def independent_operator(r, g, gamma, mu):
    return vector(
        canonical(
            matrix(r, len(g)),
            g,
            gamma,
            mu,
            1.0,
        )
    )


def finite_difference(r, g, gamma, mu):
    q = tangent(len(g))

    columns = []

    for direction in q.T:
        active = np.abs(direction) > 1e-12

        h = min(
            1e-6,
            0.1 * np.min(
                r[active]
                / np.abs(direction[active])
            ),
        )

        upper = independent_operator(
            r + h * direction,
            g, gamma, mu,
        )

        lower = independent_operator(
            r - h * direction,
            g, gamma, mu,
        )

        columns.append(
            q.T @ (upper - lower) / (2 * h)
        )

    return np.column_stack(columns)


@pytest.fixture
def historical():
    path = (
        CONVERGENCE
        / "injectivity_closure_results.json"
    )

    return json.loads(path.read_text())


# D01: Operator correspondence


@pytest.mark.parametrize("n", [3, 4, 6, 24])
@pytest.mark.parametrize("gamma", [0.5, 1.5, 5.0])
@pytest.mark.parametrize("mu", [0.2, 0.9])
def test_operator_correspondence(n, gamma, mu):
    r = sample(n)

    g = np.linspace(1.0, 2.0, n)

    actual, _, _, _ = calc(
        r, g, gamma, mu
    )

    expected = independent_operator(
        r, g, gamma, mu
    )

    np.testing.assert_allclose(
        actual,
        expected,
        atol=TOL,
        rtol=0,
    )

    assert abs(actual.sum() - 1.0) < TOL

    assert np.all(actual > 0)


# D02: Derivative and determinant


@pytest.mark.parametrize("n", [3, 4, 6, 24])
@pytest.mark.parametrize("gamma", [0.5, 1.5, 5.0])
@pytest.mark.parametrize("mu", [0.2, 0.9])
def test_reduced_determinant(n, gamma, mu):
    r = sample(n)

    g = np.linspace(1.0, 2.0, n)

    _, sign, logabs, jacobian = calc(
        r, g, gamma, mu
    )

    q = tangent(n)

    direct_sign, direct_log = np.linalg.slogdet(
        q.T @ jacobian @ q
    )

    reduced_sign, reduced_log = reduced(
        r, g, gamma, mu
    )

    expected_log = (
        (len(r) - 1) * np.log1p(-mu)
        + reduced_log
    )

    assert sign == direct_sign
    assert sign == reduced_sign

    assert sign != 0

    assert abs(logabs - direct_log) < 1e-8

    assert abs(logabs - expected_log) < 1e-8


@pytest.mark.parametrize("n", [3, 4, 6])
@pytest.mark.parametrize("gamma", [0.5, 1.5, 5.0])
@pytest.mark.parametrize("mu", [0.2, 0.9])
def test_independent_jacobian(n, gamma, mu):
    r = sample(n)

    g = np.linspace(1.0, 2.0, n)

    _, _, _, jacobian = calc(
        r, g, gamma, mu
    )

    q = tangent(n)

    analytical = q.T @ jacobian @ q

    numerical = finite_difference(
        r, g, gamma, mu
    )

    np.testing.assert_allclose(
        analytical,
        numerical,
        atol=2e-6,
        rtol=2e-6,
    )


@pytest.mark.parametrize("n", [3, 4, 6, 24])
@pytest.mark.parametrize("mu", [0.2, 0.9])
def test_jacobian_mass_conservation(n, mu):
    r = sample(n)

    g = np.linspace(1.0, 2.0, n)

    _, _, _, jacobian = calc(
        r, g, 1.5, mu
    )

    np.testing.assert_allclose(
        jacobian.sum(axis=0),
        np.full(len(r), 1.0 - mu),
        atol=TOL,
        rtol=0,
    )

    q = tangent(n)

    np.testing.assert_allclose(
        np.ones(len(r)) @ jacobian @ q,
        np.zeros(len(r) - 1),
        atol=TOL,
        rtol=0,
    )


@pytest.mark.parametrize("n", [3, 4, 6, 24])
def test_identity_limit(n):
    r = sample(n)

    g = np.ones(n)

    result, sign, logabs, jacobian = calc(
        r, g, 2.0, 0.0
    )

    np.testing.assert_allclose(
        result, r, atol=TOL, rtol=0
    )

    np.testing.assert_allclose(
        jacobian,
        np.eye(len(r)),
        atol=TOL,
        rtol=0,
    )

    assert sign == 1
    assert abs(logabs) < TOL


@pytest.mark.parametrize("n", [4, 6, 24])
def test_full_relaxation_rank_bound(n):
    r = sample(n)

    g = np.linspace(1.0, 2.0, n)

    _, _, _, jacobian = calc(
        r, g, 1.5, 1.0
    )

    q = tangent(n)

    projected = q.T @ jacobian @ q

    rank = np.linalg.matrix_rank(
        projected,
        tol=1e-9,
    )

    assert rank <= n - 1

    assert rank < len(r) - 1


# D03: Historical orientation reversal


def test_historical_negative_orientation(historical):
    w = historical["worst"]

    r = np.asarray(w["r"])
    g = np.asarray(w["g"])

    result, sign, logabs, _ = calc(
        r,
        g,
        w["gamma"],
        w["mu"],
    )

    assert sign == -1

    assert abs(
        logabs
        - historical["orientation"][1][1]
    ) < 1e-8

    assert np.all(result > 0)


def test_historical_positive_orientation(historical):
    w = historical["worst"]

    r = np.ones(len(w["r"])) / len(w["r"])

    g = np.asarray(w["g"])

    _, sign, logabs, _ = calc(
        r,
        g,
        w["gamma"],
        w["mu"],
    )

    assert sign == 1

    assert abs(
        logabs
        - historical["orientation"][0][1]
    ) < 1e-8


def test_orientation_high_precision(historical):
    w = historical["worst"]

    result = check(
        w["r"],
        w["g"],
        w["gamma"],
        w["mu"],
    )

    assert result["sign"] == -1
    assert result["fd_sign"] == -1

    assert result["fd_error"] < 1e-6

    assert result["min_singular"] > 0

    values = result["reduced_high_precision"]

    assert len(values) == 2

    assert all(
        float(value) < 0
        for value in values
    )

    np.testing.assert_allclose(
        float(values[0]),
        float(values[1]),
        atol=0,
        rtol=1e-12,
    )


def test_orientation_crossing(historical):
    w = historical["worst"]

    end = np.asarray(w["r"])

    start = np.ones_like(end) / len(end)

    g = np.asarray(w["g"])

    q = tangent(len(g))

    def determinant(t):
        r = (1 - t) * start + t * end

        _, _, _, jacobian = calc(
            r,
            g,
            w["gamma"],
            w["mu"],
        )

        return float(np.linalg.det(
            q.T @ jacobian @ q
        ))

    assert determinant(0.0) > 0
    assert determinant(1.0) < 0

    crossing = brentq(
        determinant,
        0.0, 1.0,
        xtol=1e-13,
    )

    assert 0.0 < crossing < 1.0

    r = (
        (1 - crossing) * start
        + crossing * end
    )

    _, _, _, jacobian = calc(
        r,
        g,
        w["gamma"],
        w["mu"],
    )

    smallest = np.linalg.svd(
        q.T @ jacobian @ q,
        compute_uv=False,
    )[-1]

    assert smallest < 1e-8


# D04: Local reconstruction


@pytest.mark.parametrize("n", [3, 4, 6])
@pytest.mark.parametrize("gamma", [0.5, 1.5, 3.0])
@pytest.mark.parametrize("mu", [0.2, 0.5])
def test_local_reconstruction(n, gamma, mu):
    r = sample(n)

    g = np.linspace(1.0, 1.5, n)

    q = tangent(n)

    target = independent_operator(
        r, g, gamma, mu
    )

    def softmax(y):
        z = np.r_[y, 0.0]

        z = np.exp(z - z.max())

        return z / z.sum()

    def equation(y):
        candidate = softmax(y)

        result = independent_operator(
            candidate, g, gamma, mu
        )

        return q.T @ (result - target)

    rng = np.random.default_rng(SEED)

    initial = (
        np.log(r[:-1] / r[-1])
        + rng.normal(0.0, 0.01, len(r) - 1)
    )

    solution = root(
        equation,
        initial,
        tol=1e-10,
    )

    recovered = softmax(solution.x)

    assert np.linalg.norm(
        equation(solution.x)
    ) < 1e-9

    np.testing.assert_allclose(
        recovered,
        r,
        atol=1e-8,
        rtol=0,
    )


# D05: Exact loss of information
# under full relaxation on a homogeneous slice


@pytest.mark.parametrize("n", [4, 6, 12, 24])
@pytest.mark.parametrize("gamma", [0.5, 1.5, 5.0])
def test_full_relaxation_collision(n, gamma):
    m = n * (n - 1) // 2

    uniform = (
        np.ones((n, n)) - np.eye(n)
    ) / m

    perturbation = np.zeros((n, n))

    for i, j, sign in [
        (0, 1, 1),
        (2, 3, 1),
        (0, 2, -1),
        (1, 3, -1),
    ]:
        perturbation[i, j] = sign
        perturbation[j, i] = sign

    epsilon = 0.1 / m

    other = uniform + epsilon * perturbation

    assert np.all(vector(other) > 0)

    assert np.linalg.norm(
        other - uniform
    ) > 0

    np.testing.assert_allclose(
        other.sum(axis=1),
        uniform.sum(axis=1),
        atol=TOL,
        rtol=0,
    )

    first = canonical(
        uniform,
        np.ones(n),
        gamma,
        1.0,
        1.0,
    )

    second = canonical(
        other,
        np.ones(n),
        gamma,
        1.0,
        1.0,
    )

    np.testing.assert_allclose(
        first, second, atol=TOL, rtol=0
    )

    # Different sorted edge weights rule out
    # every node permutation.

    assert not np.allclose(
        np.sort(vector(uniform)),
        np.sort(vector(other)),
        atol=1e-12,
        rtol=0,
    )


@pytest.mark.parametrize("n", [4, 6, 24])
@pytest.mark.parametrize("mu", [0.2, 0.5, 0.9])
def test_partial_relaxation_retains_difference(n, mu):
    m = n * (n - 1) // 2

    r = (
        np.ones((n, n)) - np.eye(n)
    ) / m

    e = np.zeros((n, n))

    for i, j, sign in [
        (0, 1, 1),
        (2, 3, 1),
        (0, 2, -1),
        (1, 3, -1),
    ]:
        e[i, j] = sign
        e[j, i] = sign

    other = r + (0.1 / m) * e

    first = canonical(
        r, np.ones(n), 2.0, mu, 1.0
    )

    second = canonical(
        other, np.ones(n), 2.0, mu, 1.0
    )

    np.testing.assert_allclose(
        second - first,
        (1.0 - mu) * (other - r),
        atol=TOL,
        rtol=0,
    )

    assert np.linalg.norm(
        second - first
    ) > 0


# D06: Historical evidence integrity


def test_historical_scan_structure(historical):
    rows = historical["canonical"]

    assert len(rows) == 24

    assert sum(
        row["samples"] for row in rows
    ) == 2400

    assert sum(
        row["negative"] for row in rows
    ) == 2

    assert sum(
        row["zero"] for row in rows
    ) == 0


def test_archived_preimage_residuals(historical):
    w = historical["worst"]

    g = np.asarray(w["g"])

    target = independent_operator(
        np.asarray(w["r"]),
        g,
        w["gamma"],
        w["mu"],
    )

    assert historical["preimages"]

    for item in historical["preimages"]:
        r = np.asarray(item["r"])

        assert np.all(r > 0)
        assert abs(r.sum() - 1.0) < TOL

        result = independent_operator(
            r,
            g,
            w["gamma"],
            w["mu"],
        )

        assert np.max(
            np.abs(result - target)
        ) < 1e-10

    # A single recovered preimage is not
    # evidence of an explicit collision.
