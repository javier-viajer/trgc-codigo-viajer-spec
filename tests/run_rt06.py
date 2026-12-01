"""RT06: integrated scientific regression controller.

Runs all established RT03-RT05 test groups in isolated
Python processes.

Does not execute historical long-running campaigns.
Does not modify the scientific implementations.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "rt06-results"

BASELINE = (
    "6157b003d2c1430519f7c9585d8635e579631b2a"
)

GROUPS = {
    "RT03": {
        "expected": 7,
        "files": [
            "tests/test_environment_rt06.py",
        ],
    },
    "RT04": {
        "expected": 87,
        "files": [
            "tests/test_jacobian_rt04b.py",
            "tests/test_dynamics_rt04c.py",
        ],
    },
    "RT05A": {
        "expected": 127,
        "files": [
            "tests/test_canonical_operator_rt05a.py",
        ],
    },
    "RT05B": {
        "expected": 163,
        "files": [
            "tests/test_symmetry_rt05b.py",
            "convergence/test_canonical_symmetry_audit.py",
            "convergence/test_relational_equivariance_audit.py",
            "convergence/test_symmetry_audit.py",
        ],
    },
    "RT05C": {
        "expected": 184,
        "files": [
            "tests/test_stability_rt05c.py",
        ],
    },
    "RT05D": {
        "expected": 126,
        "files": [
            "tests/test_injectivity_rt05d.py",
        ],
    },
}

EXPECTED_TOTAL = 694

PROTECTED_PATHS = [
    "convergence/",
    "dynamics/",
    "v1.6/",
    "v1.7/",
]


def git(*args):
    return subprocess.check_output(
        ["git", *args],
        cwd=ROOT,
    ).decode().strip()


def sha256(path):
    digest = hashlib.sha256()

    with path.open("rb") as stream:
        for chunk in iter(
            lambda: stream.read(1024 * 1024),
            b"",
        ):
            digest.update(chunk)

    return digest.hexdigest()


def protected_diff():
    changed = git(
        "diff",
        "--name-only",
        BASELINE,
        "HEAD",
        "--",
        *PROTECTED_PATHS,
    )

    return changed.splitlines() if changed else []


def working_tree_diff():
    changed = git(
        "status",
        "--porcelain",
        "--untracked-files=no",
    )

    return changed.splitlines() if changed else []


def read_junit(path):
    xml = ET.parse(path).getroot()

    suites = (
        [xml]
        if xml.tag == "testsuite"
        else list(xml.iter("testsuite"))
    )

    return {
        key: sum(
            int(suite.get(key, 0))
            for suite in suites
        )
        for key in [
            "tests",
            "failures",
            "errors",
            "skipped",
        ]
    }


def run_group(name, group):
    xml = OUTPUT / f"{name}.xml"
    log = OUTPUT / f"{name}.log"

    if xml.exists():
        xml.unlink()

    for item in group["files"]:
        if not (ROOT / item).is_file():
            raise FileNotFoundError(item)

    command = [
        sys.executable,
        "-m",
        "pytest",
        *group["files"],
        "-v",
        "--tb=short",
        f"--junitxml={xml}",
    ]

    environment = os.environ.copy()

    environment.update({
        "OPENBLAS_NUM_THREADS": "1",
        "OMP_NUM_THREADS": "1",
        "MKL_NUM_THREADS": "1",
        "PYTHONHASHSEED": "0",
        "PYTHONDONTWRITEBYTECODE": "1",
    })

    started = time.monotonic()

    completed = subprocess.run(
        command,
        cwd=ROOT,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=600,
        check=False,
    )

    duration = time.monotonic() - started

    log.write_text(
        completed.stdout,
        encoding="utf-8",
    )

    print(completed.stdout, flush=True)

    if not xml.exists():
        raise RuntimeError(
            f"{name}: missing JUnit report"
        )

    counts = read_junit(xml)

    passed = (
        counts["tests"]
        - counts["failures"]
        - counts["errors"]
        - counts["skipped"]
    )

    success = (
        completed.returncode == 0
        and counts["tests"] == group["expected"]
        and passed == group["expected"]
        and counts["failures"] == 0
        and counts["errors"] == 0
        and counts["skipped"] == 0
    )

    return {
        "group": name,
        "expected": group["expected"],
        **counts,
        "passed": passed,
        "returncode": completed.returncode,
        "seconds": duration,
        "status": "PASS" if success else "FAIL",
    }


def source_manifest():
    sources = {
        "requirements.txt",
        "requirements-dev.txt",
        "tests/run_rt06.py",
        ".github/workflows/rt06-ci.yml",
    }

    for group in GROUPS.values():
        sources.update(group["files"])

    tracked = git("ls-files")

    sources.update(
        item
        for item in tracked.splitlines()
        if item.startswith(
            ("convergence/", "dynamics/")
        )
        and item.endswith(".py")
    )

    lines = []

    for item in sorted(sources):
        path = ROOT / item

        lines.append(
            f"{sha256(path)} {item}"
        )

    (OUTPUT / "source-sha256.txt").write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def main():
    OUTPUT.mkdir(
        parents=True,
        exist_ok=True,
    )

    if sum(
        item["expected"]
        for item in GROUPS.values()
    ) != EXPECTED_TOTAL:
        raise RuntimeError(
            "Inconsistent expected test count"
        )

    changed_before = protected_diff()
    dirty_before = working_tree_diff()

    results = []

    for name, group in GROUPS.items():
        print(
            f"\n=== {name} ===",
            flush=True,
        )

        try:
            result = run_group(name, group)

        except Exception as exc:
            result = {
                "group": name,
                "expected": group["expected"],
                "tests": 0,
                "passed": 0,
                "failures": 0,
                "errors": 1,
                "skipped": 0,
                "status": "FAIL",
                "exception": repr(exc),
            }

        results.append(result)

    changed_after = protected_diff()
    dirty_after = working_tree_diff()

    totals = {
        key: sum(
            item.get(key, 0)
            for item in results
        )
        for key in [
            "expected",
            "tests",
            "passed",
            "failures",
            "errors",
            "skipped",
        ]
    }

    integrity = (
        not changed_before
        and not changed_after
        and not dirty_before
        and not dirty_after
    )

    success = (
        all(
            item["status"] == "PASS"
            for item in results
        )
        and totals["tests"] == EXPECTED_TOTAL
        and totals["passed"] == EXPECTED_TOTAL
        and totals["failures"] == 0
        and totals["errors"] == 0
        and totals["skipped"] == 0
        and integrity
    )

    report = {
        "stage": "RT06",
        "status": "PASS" if success else "FAIL",
        "commit": git("rev-parse", "HEAD"),
        "baseline": BASELINE,
        "github_run_id": os.getenv(
            "GITHUB_RUN_ID"
        ),
        "python": sys.version,
        "groups": results,
        "totals": totals,
        "integrity": {
            "status": (
                "PASS" if integrity else "FAIL"
            ),
            "protected_paths": PROTECTED_PATHS,
            "changed_before": changed_before,
            "changed_after": changed_after,
            "dirty_before": dirty_before,
            "dirty_after": dirty_after,
        },
        "scope": {
            "integrated_regression": True,
            "historical_campaigns_recomputed": False,
            "global_equivalence_claimed": False,
            "v16_v17_isolated": True,
        },
        "governance": {
            "level_II": "retained",
            "level_III": "open",
            "lambda": "reserved_fourth_factor",
        },
    }

    text = json.dumps(
        report,
        indent=2,
        allow_nan=False,
    )

    (OUTPUT / "summary.json").write_text(
        text + "\n",
        encoding="utf-8",
    )

    source_manifest()

    print(text, flush=True)

    if success:
        print(
            "RT06 INTEGRATED VERIFICATION: PASS"
        )

        return 0

    print(
        "RT06 INTEGRATED VERIFICATION: FAIL"
    )

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
