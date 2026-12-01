"""RT05-B: symmetry, equivariance and quotient verification.

Distinguishes:
- Geometric node permutations.
- Global Z4 state translations.
- Fixed invariant subspaces.
- Orbit quotients.

Historical reference models are not identified with Episode 44.
"""

import itertools
import math

import numpy as np
import pytest

from convergence.canonical_operator_audit import canonical

from convergence.canonical_symmetry_audit import (
    audit as canonical_symmetry_audit,
    rotation,
    compose,
    orbit_counts,
)

from convergence.relational_equivariance_audit import (
    random_relation,
    transform,
    rotational_projection,
    stratified_generators,
    edge_orbits,
    reference_operator,
    mass,
)

from convergence.quotient_space_audit import (
    EDGES,
    G,
    matrix,
    partition,
    reconstruct,
    step,
    swap,
)


N = 24
TOL = 1e-10
SEED = 20261201


@pytest.fixture
def relation():
    return random_relation(
        np.random.default_rng(SEED)
    )


@pytest.fixture
def weights():
    return np.tile(
        np.linspace(1.0, 2.0, 6), 4
    )


# B01: Exact group structure


@pytest.mark.parametrize(
    "a,b",
    list(itertools.product(range(4), repeat=2)),
)
def test_rotation_group_law(a, b):
    assert compose(
        rotation(a), rotation(b)
    ) == rotation((a + b) % 4)


@pytest.mark.parametrize("a", range(4))
def test_rotation_inverse(a):
    assert compose(
        rotation(a), rotation(-a)
    ) == tuple(range(N))


@pytest.mark.parametrize("q", [1, 2, 3, 4])
def test_burnside_orbit_counts(q):
    result = orbit_counts(q)

    expected = (
        q ** 24
        + q ** 12
        + 2 * q ** 6
    ) // 4

    assert result["total"] == expected

    assert sum(
        size * result[size]
        for size in [1, 2, 4]
    ) == q ** 24


def test_binary_stabilizer_classes():
    result = orbit_counts(2)

    assert result[1] == 64
    assert result[2] == 2016
    assert result[4] == 4193280
    assert result["total"] == 4195360


def test_stratified_group_order():
    result = canonical_symmetry_audit()

    assert result[
        "strata_only_group_order"
    ] == math.factorial(4) ** 6

    assert result[
        "strata_only_group_order"
    ] == 191102976


# B02: Exact edge orbit partitions


@pytest.mark.parametrize(
    "group,expected",
    [
        ("S24", 1),
        ("Z4", 72),
        ("Z2", 144),
        ("stratified", 21),
    ],
)
def test_edge_partition(group, expected):
    generators = {
        "S24": [
            swap(i, i + 1)
            for i in range(23)
        ],
        "Z4": [rotation(1)],
        "Z2": [rotation(2)],
        "stratified": stratified_generators(),
    }

    groups = partition(generators[group])

    assert len(groups) == expected

    flattened = [
        e for orbit in groups for e in orbit
    ]

    assert len(flattened) == 276
    assert len(set(flattened)) == 276
    assert set(flattened) == set(EDGES)


def test_rotational_edge_orbit_sizes():
    groups = edge_orbits([
        rotation(k) for k in range(4)
    ])

    sizes = [len(o) for o in groups]

    assert sizes.count(2) == 6
    assert sizes.count(4) == 66
    assert sum(sizes) == 276


def test_stratified_edge_orbit_sizes():
    groups = edge_orbits(
        stratified_generators()
    )

    sizes = [len(o) for o in groups]

    assert sizes.count(6) == 6
    assert sizes.count(16) == 15
    assert sum(sizes) == 276


def test_burnside_fixed_edges():
    counts = []

    for k in range(4):
        p = rotation(k)

        counts.append(sum(
            tuple(sorted((p[i], p[j]))) == (i, j)
            for i, j in EDGES
        ))

    assert counts == [276, 0, 12, 0]
    assert sum(counts) // 4 == 72


# B03: Canonical equivariance


@pytest.mark.parametrize("k", range(4))
@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0])
@pytest.mark.parametrize("mu", [0.2, 0.9, 1.0])
def test_canonical_rotation(
    k, gamma, mu, relation, weights
):
    p = rotation(k)

    lhs = canonical(
        transform(relation, p),
        weights,
        gamma,
        mu,
        1.0,
    )

    rhs = transform(
        canonical(
            relation, weights, gamma, mu, 1.0
        ),
        p,
    )

    np.testing.assert_allclose(
        lhs, rhs, atol=TOL, rtol=0
    )


@pytest.mark.parametrize("index", range(18))
def test_canonical_stratified(
    index, relation, weights
):
    p = stratified_generators()[index]

    lhs = canonical(
        transform(relation, p),
        weights,
        2.0,
        0.5,
        1.0,
    )

    rhs = transform(
        canonical(
            relation, weights, 2.0, 0.5, 1.0
        ),
        p,
    )

    np.testing.assert_allclose(
        lhs, rhs, atol=TOL, rtol=0
    )


def test_broken_weight_equivariance(
    relation, weights
):
    g = weights.copy()
    g[0] *= 2

    p = rotation(1)

    lhs = canonical(
        transform(relation, p),
        g, 2.0, 0.5, 1.0,
    )

    rhs = transform(
        canonical(
            relation, g, 2.0, 0.5, 1.0
        ),
        p,
    )

    assert np.linalg.norm(lhs - rhs) > 1e-6


def test_joint_weight_covariance(
    relation, weights
):
    p = np.arange(N)
    p[0], p[1] = p[1], p[0]

    lhs = canonical(
        transform(relation, p),
        weights[p],
        2.0,
        0.5,
        1.0,
    )

    rhs = transform(
        canonical(
            relation, weights, 2.0, 0.5, 1.0
        ),
        p,
    )

    np.testing.assert_allclose(
        lhs, rhs, atol=TOL, rtol=0
    )


# B04: Invariant projection


def test_projection_idempotence(relation):
    projected = rotational_projection(relation)

    np.testing.assert_allclose(
        rotational_projection(projected),
        projected,
        atol=TOL,
        rtol=0,
    )


def test_projection_mass(relation):
    projected = rotational_projection(relation)

    assert abs(
        mass(projected) - mass(relation)
    ) < TOL


@pytest.mark.parametrize("k", range(4))
def test_projection_invariance(k, relation):
    projected = rotational_projection(relation)

    np.testing.assert_allclose(
        transform(projected, rotation(k)),
        projected,
        atol=TOL,
        rtol=0,
    )


def test_projection_self_adjoint(relation):
    rng = np.random.default_rng(SEED + 1)

    other = random_relation(rng)

    lhs = np.sum(
        rotational_projection(relation) * other
    )

    rhs = np.sum(
        relation * rotational_projection(other)
    )

    assert abs(lhs - rhs) < TOL


def test_projection_rank():
    columns = []

    for index in range(276):
        x = np.zeros(276)
        x[index] = 1.0

        projected = rotational_projection(
            matrix(x)
        )

        columns.append(
            projected[np.triu_indices(N, 1)]
        )

    operator = np.column_stack(columns)

    assert np.linalg.matrix_rank(
        operator, tol=TOL
    ) == 72


@pytest.mark.parametrize("gamma", [0.5, 1.0, 2.0])
def test_invariant_trajectory(
    gamma, relation, weights
):
    r = rotational_projection(relation)

    for _ in range(20):
        r = canonical(
            r, weights, gamma, 0.2, 1.0
        )

        np.testing.assert_allclose(
            r,
            transform(r, rotation(1)),
            atol=TOL,
            rtol=0,
        )

        assert abs(mass(r) - 1.0) < TOL


def test_reference_invariant_trajectory(
    relation, weights
):
    r = rotational_projection(relation)

    for _ in range(20):
        r = reference_operator(r, weights)

        np.testing.assert_allclose(
            r,
            transform(r, rotation(1)),
            atol=TOL,
            rtol=0,
        )


# B05: Global Z4 state quotient
#
# Independent theorem-level construction.
# Not an execution of the frozen Episode 44 motor.


def oriented_relation(x):
    x = np.asarray(x, dtype=np.int64)

    roots = np.array([
        1 + 0j,
        0 + 1j,
        -1 + 0j,
        0 - 1j,
    ])

    differences = (
        x[None, :] - x[:, None]
    ) % 4

    return roots[differences]


def canonical_state(x):
    x = np.asarray(x, dtype=np.int64)

    return (x - x[0]) % 4


@pytest.mark.parametrize("shift", range(4))
def test_global_state_rotation(shift):
    rng = np.random.default_rng(SEED)

    x = rng.integers(0, 4, N)
    y = (x + shift) % 4

    np.testing.assert_array_equal(
        oriented_relation(x),
        oriented_relation(y),
    )

    np.testing.assert_array_equal(
        canonical_state(x),
        canonical_state(y),
    )


def test_oriented_quotient_exact_fibers():
    # Exhaustive reduced-domain verification:
    # 4^4 states, each fiber must have size four.

    fibers = {}

    for values in itertools.product(
        range(4), repeat=4
    ):
        x = np.array(values)

        key = oriented_relation(x).tobytes()

        fibers.setdefault(key, []).append(x)

    assert len(fibers) == 4 ** 3

    for states in fibers.values():
        assert len(states) == 4

        representatives = {
            tuple(canonical_state(x))
            for x in states
        }

        assert len(representatives) == 1


def test_oriented_relation_reconstruction():
    rng = np.random.default_rng(SEED)

    roots = np.array([
        1 + 0j,
        0 + 1j,
        -1 + 0j,
        0 - 1j,
    ])

    for _ in range(128):
        x = rng.integers(0, 4, N)

        q = oriented_relation(x)

        reconstructed = np.argmax(
            q[0, :, None] == roots[None, :],
            axis=1,
        )

        np.testing.assert_array_equal(
            reconstructed,
            canonical_state(x),
        )


def test_oriented_cycle_consistency():
    rng = np.random.default_rng(SEED)

    x = rng.integers(0, 4, N)

    q = oriented_relation(x)

    for i, j, k in itertools.product(
        range(N), repeat=3
    ):
        assert q[i, j] * q[j, k] == q[i, k]


def test_global_rotation_action_is_free():
    rng = np.random.default_rng(SEED)

    x = rng.integers(0, 4, N)

    orbit = {
        tuple((x + k) % 4)
        for k in range(4)
    }

    assert len(orbit) == 4
    assert 4 ** 24 // 4 == 4 ** 23


# B06: Information loss and negative controls


def test_real_projection_loses_orientation():
    x = np.zeros(N, dtype=int)
    x[1] = 1

    y = (-x) % 4

    qx = oriented_relation(x)
    qy = oriented_relation(y)

    np.testing.assert_array_equal(
        qx.real, qy.real
    )

    assert not np.array_equal(qx, qy)

    assert not np.array_equal(
        canonical_state(x),
        canonical_state(y),
    )


def test_symmetrization_has_nontrivial_kernel():
    a = np.zeros((N, N))
    a[0, 1] = 1.0
    a[1, 0] = -1.0

    assert np.linalg.norm(a) > 0

    np.testing.assert_array_equal(
        (a + a.T) / 2.0,
        np.zeros((N, N)),
    )


@pytest.mark.parametrize(
    "a,b",
    list(
        itertools.combinations_with_replacement(
            range(1, 7), 2
        )
    ),
)
def test_single_edge_signature(a, b):
    s1 = a + b
    s2 = a * a + b * b

    recovered = reconstruct(s1, s2)

    np.testing.assert_allclose(
        recovered,
        [a, b],
        atol=TOL,
        rtol=0,
    )


@pytest.mark.parametrize(
    "a,b",
    [(0, 0), (2, 1), (2, 4), (2, 5)],
)
def test_invalid_signature(a, b):
    with pytest.raises(ValueError):
        reconstruct(a, b)


def test_single_edge_rotation_collision():
    e = (0, 1)
    f = (0, 7)

    groups = partition([rotation(1)])

    assert not any(
        e in orbit and f in orbit
        for orbit in groups
    )

    assert G[e[0]] + G[e[1]] == (
        G[f[0]] + G[f[1]]
    )

    assert G[e[0]] ** 2 + G[e[1]] ** 2 == (
        G[f[0]] ** 2 + G[f[1]] ** 2
    )


def test_single_edge_fixed_points():
    for index in range(276):
        x = np.zeros(276)
        x[index] = 1.0

        r = matrix(x)

        np.testing.assert_allclose(
            step(r, G),
            r,
            atol=TOL,
            rtol=0,
        )


@pytest.mark.parametrize(
    "group",
    ["Z4", "Z2", "stratified"],
)
def test_distinct_single_edge_quotient_distance(
    group
):
    generators = {
        "Z4": [rotation(1)],
        "Z2": [rotation(2)],
        "stratified": stratified_generators(),
    }

    groups = partition(generators[group])

    first = groups[0][0]
    second_orbit = groups[1]

    x = np.zeros(276)
    x[EDGES.index(first)] = 1.0

    distances = []

    for edge in second_orbit:
        y = np.zeros(276)
        y[EDGES.index(edge)] = 1.0

        distances.append(
            np.linalg.norm(x - y)
        )

    assert abs(
        min(distances) - np.sqrt(2)
    ) < TOL
