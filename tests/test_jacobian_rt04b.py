"""RT04-B regression tests for the 47D Jacobian."""

import numpy as np
import pytest

from dynamics.coupling_47d import (
    default_operators_47d,
    step_47d,
)

from dynamics.jacobian_47d import (
    compute_jacobian_47d,
    project_non_neutral,
)


@pytest.fixture(scope="module")
def ops():
    return default_operators_47d()


def analytic_jacobian(state, coup, ops, q):
    """Independent analytic Jacobian in a local angular chart."""

    K = ops["topo_24"]
    D = ops["sigma_23"]
    B = ops["pi_3_4"]

    J = np.zeros((47, 47))

    J[:24, :24] = (
        0.965 * (1.0 - coup) * np.eye(24)
        + coup * K
    )

    J[:24, 24:46] = coup * B
    J[24:46, :24] = coup * B.T
    J[24:46, 24:46] = D

    m = state[:24].reshape(6, 4)

    shear = 0.0
    gradient = np.zeros((6, 4))

    for j in range(6):
        previous = (j - 1) % 6

        for k in range(3):
            shear += m[j, k] * m[previous, k + 1]

            gradient[j, k] += m[previous, k + 1]
            gradient[previous, k + 1] += m[j, k]

    scale = coup * (1.0 + q)

    J[46, :24] = (
        scale
        * 0.02
        * (1.0 - np.tanh(shear) ** 2)
        * gradient.ravel()
    )

    J[46, 24:46] = (
        scale * 0.015 * np.linspace(-1, 1, 22)
    )

    J[46, 46] = 1.0

    return J


@pytest.mark.parametrize(
    "theta",
    [0.0, 1e-9, np.pi, 2 * np.pi - 1e-9],
)
@pytest.mark.parametrize("coup", [0.0, 0.1, 1.0])
def test_neutral_phase(theta, coup, ops):
    state = np.zeros(47)
    state[46] = theta

    J = compute_jacobian_47d(
        state, coup, ops=ops
    )

    expected = np.zeros(47)
    expected[46] = 1.0

    np.testing.assert_allclose(
        J[:, 46],
        expected,
        atol=1e-7,
        rtol=0,
    )


@pytest.mark.parametrize("coup", [0.0, 0.1, 0.5, 1.0])
@pytest.mark.parametrize("q", [-1.0, 0.0, 0.5])
def test_analytic_agreement(coup, q, ops):
    rng = np.random.default_rng(20261201)

    state = rng.normal(0.0, 0.2, 47)

    state[46] = 0.0

    output = step_47d(
        state, coup, ops=ops, cuarto_factor=q
    )

    # Force the output phase onto the angular cut.
    state[46] = (-output[46]) % (2 * np.pi)

    numerical = compute_jacobian_47d(
        state,
        coup,
        ops=ops,
        cuarto_factor=q,
    )

    analytical = analytic_jacobian(
        state, coup, ops, q
    )

    np.testing.assert_allclose(
        numerical,
        analytical,
        atol=1e-7,
        rtol=0,
    )


@pytest.mark.parametrize("coup", [0.0, 0.1, 0.5, 1.0])
def test_transverse_spectrum(coup, ops):
    state = np.zeros(47)

    J = compute_jacobian_47d(
        state, coup, ops=ops
    )

    projected, rho, norm = project_non_neutral(J)

    expected = analytic_jacobian(
        state, coup, ops, 0.0
    )[:46, :46]

    expected_rho = np.max(
        np.abs(np.linalg.eigvalsh(expected))
    )

    np.testing.assert_allclose(
        projected[:46, :46],
        expected,
        atol=1e-10,
        rtol=0,
    )

    assert np.all(projected[46, :] == 0)
    assert np.all(projected[:, 46] == 0)

    assert abs(rho - expected_rho) < 1e-9
    assert abs(norm - expected_rho) < 1e-9


@pytest.mark.parametrize(
    "eps",
    [0.0, -1e-7, np.nan, np.inf, np.pi],
)
def test_invalid_eps(eps, ops):
    with pytest.raises(ValueError):
        compute_jacobian_47d(
            np.zeros(47),
            0.1,
            ops=ops,
            eps=eps,
        )


def test_invalid_shape(ops):
    with pytest.raises(ValueError):
        compute_jacobian_47d(
            np.zeros(46), 0.1, ops=ops
        )


def test_nonfinite_state(ops):
    state = np.zeros(47)
    state[0] = np.nan

    with pytest.raises(ValueError):
        compute_jacobian_47d(
            state, 0.1, ops=ops
        )
