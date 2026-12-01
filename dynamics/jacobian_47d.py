"""Numerical Jacobian on R^46 x S^1.

RT04-B:
Circular finite differences for the angular coordinate.
The original dynamical operators remain unchanged.
"""

from __future__ import annotations

import numpy as np

from dynamics.coupling_47d import step_47d


def compute_jacobian_47d(
    state: np.ndarray,
    coup: float,
    ops: dict[str, np.ndarray] | None = None,
    eps: float = 1e-7,
    cuarto_factor: float = 0.0,
) -> np.ndarray:
    """Compute the Jacobian using centered finite differences.

    The first 46 coordinates are Euclidean.
    The final coordinate belongs to S^1.
    """

    if not np.isfinite(eps) or not 0.0 < eps < np.pi / 2:
        raise ValueError(
            "eps must be finite and satisfy 0 < eps < pi/2."
        )

    x = np.asarray(state, dtype=float)

    if x.shape != (47,):
        raise ValueError(
            f"Expected state shape (47,), received {x.shape}."
        )

    if not np.all(np.isfinite(x)):
        raise ValueError("State must contain finite values.")

    dim = x.size
    jac = np.zeros((dim, dim), dtype=float)

    for col in range(dim):
        delta = np.zeros(dim, dtype=float)
        delta[col] = eps

        f_plus = step_47d(
            x + delta,
            coup=coup,
            ops=ops,
            cuarto_factor=cuarto_factor,
        )

        f_minus = step_47d(
            x - delta,
            coup=coup,
            ops=ops,
            cuarto_factor=cuarto_factor,
        )

        difference = f_plus - f_minus

        # RT04-B: shortest signed angular difference.
        angle = difference[46]

        difference[46] = np.arctan2(
            np.sin(angle),
            np.cos(angle),
        )

        jac[:, col] = difference / (2.0 * eps)

    return jac


def project_non_neutral(
    jacobian: np.ndarray,
    neutral_idx: int = 46,
) -> tuple[np.ndarray, float, float]:
    """Project onto the complement of the neutral phase mode.

    Returns:
        j_perp, rho_ntriv, norm_j_perp
    """

    jac = np.asarray(jacobian, dtype=float)

    if jac.ndim != 2 or jac.shape[0] != jac.shape[1]:
        raise ValueError("Jacobian must be a square matrix.")

    dim = jac.shape[0]

    if not 0 <= neutral_idx < dim:
        raise IndexError("neutral_idx out of range.")

    proj_perp = np.eye(dim, dtype=float)
    proj_perp[neutral_idx, neutral_idx] = 0.0

    j_perp = proj_perp @ jac @ proj_perp

    mask = [
        i for i in range(dim)
        if i != neutral_idx
    ]

    j_sub = jac[np.ix_(mask, mask)]

    eigvals = np.linalg.eigvals(j_sub)

    rho_ntriv = (
        float(np.max(np.abs(eigvals)))
        if eigvals.size > 0
        else 0.0
    )

    norm_j_perp = float(
        np.linalg.norm(j_perp, ord=2)
    )

    return j_perp, rho_ntriv, norm_j_perp
