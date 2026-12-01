"""RT06: permanent scientific environment checks.

Reference environment established during RT03.

Historical environments remain isolated.
"""

import sys
import importlib.metadata as metadata

import numpy as np
import scipy.linalg
import mpmath as mp
import networkx as nx
import numba


def test_python_version():
    assert sys.version_info[:3] == (3, 13, 5)


def test_dependency_versions():
    expected = {
        "numpy": "2.3.5",
        "scipy": "1.17.0",
        "mpmath": "1.3.0",
        "networkx": "3.6.1",
        "numba": "0.65.1",
        "pytest": "8.3.5",
    }

    for package, version in expected.items():
        assert metadata.version(package) == version


def test_numpy():
    matrix = np.array([
        [2.0, 1.0],
        [1.0, 2.0],
    ])

    result = matrix @ np.array([1.0, 2.0])

    np.testing.assert_allclose(
        result,
        [4.0, 5.0],
        rtol=0,
        atol=1e-12,
    )


def test_scipy():
    matrix = np.array([
        [2.0, 1.0],
        [1.0, 2.0],
    ])

    eigenvalues = scipy.linalg.eigvalsh(matrix)

    np.testing.assert_allclose(
        eigenvalues,
        [1.0, 3.0],
        rtol=0,
        atol=1e-12,
    )


def test_mpmath():
    with mp.workdps(50):
        error = abs(mp.sqrt(2) ** 2 - 2)

        assert error < mp.mpf("1e-45")

    interval = mp.iv.mpf([1, 2])

    result = interval * interval

    assert float(result.a) <= 1.0
    assert float(result.b) >= 4.0


def test_networkx():
    graph = nx.cycle_graph(24)

    assert graph.number_of_nodes() == 24
    assert graph.number_of_edges() == 24

    assert nx.is_connected(graph)

    assert nx.shortest_path_length(
        graph, 0, 12
    ) == 12


def test_numba():
    @numba.njit
    def sum_squares(n):
        total = 0

        for i in range(n):
            total += i * i

        return total

    assert sum_squares(10) == 285

    assert len(
        sum_squares.nopython_signatures
    ) > 0
