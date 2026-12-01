"""RT04-C: integrated verification of the 47D dynamics.

Historical operators and dynamical equations remain unchanged.

Numerical regression tests are not interval certificates.
The parameter cuarto_factor is not identified with lambda.
"""

from __future__ import annotations

import numpy as np
import pytest

from scipy.optimize import brentq

from dynamics.topology_276 import (
    build_z4_permutation_matrix,
    build_parabolic_coordinates,
    build_edges_276,
    build_sigma_23_operator,
)

from dynamics.coupling_47d import (
    build_pi_3_to_4,
    default_operators_47d,
    step_47d,
)

from dynamics.jacobian_47d import (
    compute_jacobian_47d,
    project_non_neutral,
)


TOL = 1e-10
SEED = 20261201
TAU = 2.0 * np.pi


@pytest.fixture(scope="module")
def ops():
    return default_operators_47d()


def circular_difference(a, b):
    return np.arctan2(
        np.sin(a - b),
        np.cos(a - b),
    )


def linear_operator(c, ops):
    K = ops["topo_24"]
    D = ops["sigma_23"]
    B = ops["pi_3_4"]

    A = (
        0.965 * (1.0 - c) * np.eye(24)
        + c * K
    )

    return np.block([
        [A, c * B],
        [c * B.T, D],
    ])


def spectral_radius(c, ops):
    eigenvalues = np.linalg.eigvalsh(
        linear_operator(c, ops)
    )

    return float(np.max(np.abs(eigenvalues)))


# C01: Geometry


def test_parabolic_geometry():
    coordinates = build_parabolic_coordinates()

    assert coordinates.shape == (24, 3)

    np.testing.assert_allclose(
        coordinates[:, 2],
        np.sum(coordinates[:, :2] ** 2, axis=1),
        atol=TOL,
        rtol=0,
    )

    assert len(np.unique(coordinates, axis=0)) == 24


def test_complete_edge_support(ops):
    K = ops["topo_24"]

    assert K.shape == (24, 24)

    edges = K[np.triu_indices(24, 1)]

    assert edges.size == 276
    assert np.count_nonzero(edges > 0) == 276


@pytest.mark.parametrize("scale", [0.5, 1.0, 2.0])
def test_geometric_operator(scale):
    K = build_edges_276(length_scale=scale)

    np.testing.assert_allclose(
        K, K.T, atol=TOL, rtol=0
    )

    eigenvalues = np.linalg.eigvalsh(K)

    assert eigenvalues.min() >= 0.93 - TOL
    assert abs(eigenvalues.max() - 1.0) < TOL


# C02: Geometric Z4 symmetry


def test_z4_generator():
    P = build_z4_permutation_matrix()

    np.testing.assert_allclose(
        P.T @ P, np.eye(24), atol=TOL
    )

    np.testing.assert_allclose(
        np.linalg.matrix_power(P, 4),
        np.eye(24),
        atol=TOL,
    )

    for k in [1, 2, 3]:
        assert not np.allclose(
            np.linalg.matrix_power(P, k),
            np.eye(24),
        )


@pytest.mark.parametrize("power", [1, 2, 3, 4])
def test_geometric_equivariance(power, ops):
    P = np.linalg.matrix_power(
        build_z4_permutation_matrix(), power
    )

    K = ops["topo_24"]

    np.testing.assert_allclose(
        P @ K,
        K @ P,
        atol=TOL,
        rtol=0,
    )


# C03: Matrix operators


def test_sigma_operator():
    D = build_sigma_23_operator()

    assert D.shape == (22, 22)

    np.testing.assert_allclose(
        D, D.T, atol=TOL
    )

    eigenvalues = np.linalg.eigvalsh(D)

    assert eigenvalues.min() > 0
    assert eigenvalues.max() < 1


def test_coupling_operator():
    B = build_pi_3_to_4()

    assert B.shape == (24, 22)

    assert np.linalg.matrix_rank(
        B, tol=1e-10
    ) == 6

    assert abs(
        np.linalg.norm(B, ord=2) - 1.0
    ) < TOL


def test_coupling_analytic_normalization(ops):
    i = np.arange(24)[:, None]
    l = np.arange(22)[None, :]

    expected = (
        np.cos(
            np.pi * (i % 4) / 2
            - 2 * np.pi * ((i // 4) % 3) / 3
        )
        * np.sin(
            np.pi * (l + 1) * (i // 4 + 1) / 23
        )
        / np.sqrt(23)
    )

    np.testing.assert_allclose(
        ops["pi_3_4"],
        expected,
        atol=TOL,
        rtol=0,
    )


@pytest.mark.parametrize("c", [0.0, 0.1, 0.5, 1.0])
def test_block_symmetry(c, ops):
    L = linear_operator(c, ops)

    assert L.shape == (46, 46)

    np.testing.assert_allclose(
        L, L.T, atol=TOL, rtol=0
    )


# C04: Complete trajectories


@pytest.mark.parametrize("c", [0.0, 0.01, 0.1, 0.5])
@pytest.mark.parametrize("steps", [1, 10, 50])
def test_trajectory_matrix_identity(c, steps, ops):
    rng = np.random.default_rng(SEED)

    initial = rng.normal(0.0, 0.1, 47)
    initial[46] = 0.0

    state = initial.copy()

    L = linear_operator(c, ops)

    for _ in range(steps):
        state = step_47d(state, c, ops=ops)

        assert state.shape == (47,)
        assert np.all(np.isfinite(state))
        assert 0.0 <= state[46] < TAU

    expected = (
        np.linalg.matrix_power(L, steps)
        @ initial[:46]
    )

    np.testing.assert_allclose(
        state[:46],
        expected,
        atol=1e-9,
        rtol=1e-10,
    )


# C05: Stable and unstable regimes


@pytest.mark.parametrize("c", [0.0, 0.01, 0.02])
def test_stable_regime(c, ops):
    rho = spectral_radius(c, ops)

    assert rho < 1.0

    rng = np.random.default_rng(SEED)

    state = rng.normal(0.0, 0.1, 47)
    state[46] = 0.0

    initial_norm = np.linalg.norm(state[:46])

    for _ in range(1000):
        state = step_47d(state, c, ops=ops)

    final_norm = np.linalg.norm(state[:46])

    assert final_norm <= (
        initial_norm * rho ** 1000 + 1e-12
    )

    assert final_norm < initial_norm * 1e-3


@pytest.mark.parametrize("c", [0.1, 0.5, 1.0])
def test_unstable_eigenmode(c, ops):
    L = linear_operator(c, ops)

    eigenvalues, eigenvectors = np.linalg.eigh(L)

    index = np.argmax(np.abs(eigenvalues))

    multiplier = eigenvalues[index]

    assert abs(multiplier) > 1.0

    state = np.zeros(47)
    state[:46] = eigenvectors[:, index]

    for _ in range(20):
        state = step_47d(state, c, ops=ops)

    expected = (
        multiplier ** 20
        * eigenvectors[:, index]
    )

    np.testing.assert_allclose(
        state[:46],
        expected,
        atol=1e-9,
        rtol=1e-10,
    )


# C06: Neutral phase


@pytest.mark.parametrize("c", [0.0, 0.1, 1.0])
def test_phase_translation(c, ops):
    rng = np.random.default_rng(SEED)

    x = rng.normal(0.0, 0.2, 47)
    x[46] = TAU - 1e-9

    shift = 0.73

    y = x.copy()
    y[46] = (x[46] + shift) % TAU

    fx = step_47d(x, c, ops=ops)
    fy = step_47d(y, c, ops=ops)

    np.testing.assert_allclose(
        fx[:46], fy[:46], atol=TOL
    )

    assert abs(
        circular_difference(
            fy[46], fx[46] + shift
        )
    ) < TOL


def test_fixed_phase_circle(ops):
    for c in [0.0, 0.1, 0.5, 1.0]:
        for theta in [0.0, 1.0, np.pi, TAU - 1e-9]:
            state = np.zeros(47)
            state[46] = theta

            output = step_47d(state, c, ops=ops)

            np.testing.assert_allclose(
                output, state, atol=TOL
            )


# C07: Fourth-factor parameter


@pytest.mark.parametrize("q", [-1.0, 0.5, 1.0, 2.0])
def test_fourth_factor_separation(q, ops):
    rng = np.random.default_rng(SEED)

    initial = rng.normal(0.0, 0.1, 47)
    initial[46] = 0.3

    a = initial.copy()
    b = initial.copy()

    for _ in range(100):
        a = step_47d(
            a, 0.02, ops=ops, cuarto_factor=0.0
        )

        b = step_47d(
            b, 0.02, ops=ops, cuarto_factor=q
        )

        np.testing.assert_array_equal(
            a[:46], b[:46]
        )


def test_fourth_factor_phase_scaling(ops):
    state = np.zeros(47)
    state[24:46] = np.linspace(-1.0, 1.0, 22)

    c = 0.1

    reference = step_47d(
        state, c, ops=ops, cuarto_factor=0.0
    )

    twist = circular_difference(
        reference[46], state[46]
    )

    assert abs(twist) > 1e-6

    for q in [-1.0, 0.5, 1.0, 2.0]:
        output = step_47d(
            state, c, ops=ops, cuarto_factor=q
        )

        expected = (1.0 + q) * twist

        assert abs(
            circular_difference(
                output[46], state[46] + expected
            )
        ) < TOL


# C08: Historical spectral consistency


def test_first_stability_threshold(ops):
    root = brentq(
        lambda c: spectral_radius(c, ops) - 1.0,
        0.02,
        0.04,
        xtol=1e-14,
    )

    assert abs(
        root - 0.029402412999
    ) < 5e-9

    print("First stability threshold:", root)


def test_historical_singularities(ops):
    centers = [
        0.963829706555,
        0.965948288170,
        0.966967657535,
        0.968834619244,
        0.969077640056,
        0.969377098034,
    ]

    def negative_count(c):
        return np.count_nonzero(
            np.linalg.eigvalsh(
                linear_operator(c, ops)
            ) < 0
        )

    for index, center in enumerate(centers):
        assert negative_count(
            center - 5e-9
        ) == index

        assert negative_count(
            center + 5e-9
        ) == index + 1


def test_historical_stability_crossings(ops):
    centers = [
        0.029402412999,
        0.029617919008,
        0.029908696760,
        0.032934401705,
        0.033848436721,
        0.035312216843,
    ]

    def unstable_positive_count(c):
        return np.count_nonzero(
            np.linalg.eigvalsh(
                linear_operator(c, ops)
            ) > 1.0
        )

    for index, center in enumerate(centers):
        assert unstable_positive_count(
            center - 5e-9
        ) == index

        assert unstable_positive_count(
            center + 5e-9
        ) == index + 1


def test_endpoint_spectrum(ops):
    values = np.linalg.eigvalsh(
        linear_operator(1.0, ops)
    )

    assert np.count_nonzero(values < 0) == 6

    assert np.count_nonzero(
        np.abs(values - 1.0) < 1e-10
    ) == 1

    assert values.min() > -1.0


@pytest.mark.parametrize("c", [0.0, 0.02, 0.1, 1.0])
def test_jacobian_spectral_consistency(c, ops):
    state = np.zeros(47)

    J = compute_jacobian_47d(
        state, c, ops=ops
    )

    projected, rho, norm = project_non_neutral(J)

    expected = linear_operator(c, ops)

    np.testing.assert_allclose(
        projected[:46, :46],
        expected,
        atol=TOL,
        rtol=0,
    )

    assert abs(J[46, 46] - 1.0) < 1e-7

    assert abs(
        rho - spectral_radius(c, ops)
    ) < 1e-9

    assert abs(
        norm - spectral_radius(c, ops)
    ) < 1e-9
