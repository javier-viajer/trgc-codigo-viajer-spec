SCIENTIFIC COMPUTING ENVIRONMENTS

1. Purpose

This document establishes the dependency management and reproducibility policy for the TRCG / Codigo Viajer joint research repository.

It distinguishes the general scientific development environment from the historical environments associated with individual experiments and mathematical certificates.

The introduction of a general environment does not supersede any previously certified computational environment.

2. General Research Environment

Reference Python version: 3.13.5.

Dependency| Version| Purpose
NumPy| 2.3.5| Numerical computation and linear algebra
SciPy| 1.17.0| Optimization and spectral analysis
mpmath| 1.3.0| Arbitrary precision and interval arithmetic
NetworkX| 3.6.1| Graph theory and structural analysis
Numba| 0.65.1| Accelerated numerical computation
pytest| 8.3.5| Automated testing

Scientific dependencies are defined in requirements.txt.

Development and testing dependencies are defined in requirements-dev.txt.

These files specify direct dependency versions. They do not constitute a complete transitive dependency lock.

3. Installation

Create an isolated environment using Python 3.13.5.

python -m venv .venv

Activate the environment on Linux or macOS:

source .venv/bin/activate

On Windows PowerShell:

.venv\Scripts\Activate.ps1

Install the scientific environment:

python -m pip install -r requirements.txt

For development and testing:

python -m pip install -r requirements-dev.txt

Check dependency consistency:

python -m pip check

Record the resolved environment:

python -m pip freeze

4. Historical Reproduction Environments

The following dependency configurations are preserved from the existing scientific reproduction workflows.

Programme| Python| Direct dependencies
Phase V| 3.13.5| NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0
Phase VI| 3.13.5| NumPy 2.3.5, SciPy 1.17.0
CERT10B| 3.13.5| NumPy 2.3.5, Numba 0.65.1, NetworkX 3.6.1
CERT10C| 3.13.5| NumPy 2.3.5, SciPy 1.17.0, NetworkX 3.5, Numba 0.63.1
Phase VIII| 3.13.5| NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, NetworkX 3.6.1

Historical reproduction workflows remain authoritative for their corresponding experiments.

Differences between historical dependency versions are intentional and must not be silently removed.

The general research environment is not a replacement for the historical CERT10C environment.

5. Environment Verification — RT03

The RT03 environment workflow verifies:

- Installation in an isolated virtual environment.
- Python reference version.
- Direct dependency versions.
- Dependency consistency.
- NumPy matrix operations.
- SciPy spectral computation.
- mpmath interval arithmetic.
- NetworkX graph connectivity.
- Numba JIT compilation.
- pytest execution.

The workflow records the resolved environment and verification results as downloadable GitHub Actions artifacts.

RT03 is considered complete only after successful remote execution and inspection of its results.

Environment verification does not constitute mathematical recertification.

6. Internal Dependency Audit

The repository contains an unresolved internal dependency:

- Importing module: convergence/injectivity_certification.py
- Referenced module: injectivity_closure_audit.py

The referenced module was not present in the repository tree inspected during RT03.

Its recovery and compatibility verification are assigned to RT04.

External package installation does not resolve this internal dependency.

No replacement implementation may be introduced without provenance and compatibility checks.

7. Reproducibility Policy

Every new computational experiment should record:

- Repository commit identifier.
- Python version.
- Operating system.
- Direct dependency versions.
- Resolved dependency versions.
- Random seeds, where applicable.
- Numerical tolerances.
- Execution parameters.
- Input and output checksums, where applicable.
- Known limitations and unresolved cases.

Historical certificates must retain their original provenance.

Changes to dependencies must be documented and evaluated before being incorporated into certified reproduction procedures.

8. Scientific Governance

The introduction of the general research environment preserves the established scientific governance:

- Level II retained.
- Level III open.
- Lambda reserved for fourth-factor research.
- Episode 44 frozen.
- Experimental versions v1.6 and v1.7 isolated.
- No post hoc rescaling.
- No automatic promotion of scientific claims.

No historical certificate, mathematical result or frozen experiment is modified by RT03.

9. Technical Restoration Roadmap

Stage| Scope
RT01| Independent validator repair
RT02| Independent validator test verification
RT03| General scientific environment
RT04| Executable motor and internal dependency restoration
RT05| Mathematical test consolidation
RT06| General continuous integration
RT07| Final technical audit

10. Related Files

- "Scientific dependencies" (./requirements.txt)
- "Development dependencies" (./requirements-dev.txt)
- "RT03 verification workflow" (./.github/workflows/rt03-environment.yml)
- "Project status" (./STATUS.md)
- "Changelog" (./CHANGELOG.md)
- "Architecture" (./ARCHITECTURE.md)
- "Mathematical foundations" (./MATHEMATICAL_FOUNDATIONS.md)

---

Technical restoration programme — RT03.

2026-11-30.
