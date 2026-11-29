CERTIFIED RELATIONAL COLLISIONS — INTERVAL CERTIFICATE

1. Identification

- Project: Código Viajer — Pirámide-Parábola.
- Research programme: Relational convergence.
- Phase: V — Recoverability.
- Version: 1.0.
- Certificate type: Documentary summary of interval certification.
- Verification method: Interval arithmetic and Krawczyk inclusion.
- Independent external validation: Pending.

2. Mathematical objective

Determine whether two distinct admissible relational states can produce exactly the same image under the relational evolution operator.

The objective is to establish the existence of states A and B satisfying:

- A ≠ B.
- A and B belong to the admissible relational domain.
- Φ(A) = Φ(B).

Such a collision establishes non-injectivity of the operator for the corresponding parameter regime.

3. Certification methodology

The certification procedure uses:

- Rational specification of the initial relational state.
- Interval enclosure of the Perron eigenvector.
- Interval evaluation of the relational evolution operator.
- Krawczyk inclusion for the inverse problem.
- Strict positivity of the reconstructed relational weights.
- Strict separation between the two relational states.

For each Krawczyk enclosure, the verification requires:

- Contraction bound q < 1.
- Strict inclusion within the prescribed interval box.
- Admissibility of the reconstructed state.
- Positive separation between the original and reconstructed states.

Numerical proximity alone is not considered sufficient to establish an exact collision.

4. Certified cases

COL01 — Heterogeneous noncanonical regime

Parameters:

- N = 4.
- γ = 5.
- μ = 0.9.

Conservative certification bounds:

- Reconstruction radius: 2 × 10⁻⁹.
- Contraction upper bound: 0.009.
- Inclusion upper bound: 3.4 × 10⁻¹¹.
- Minimum reconstructed edge lower bound: 0.025.
- State separation lower bound: 0.0015.

Reported certification status: PASSED.

COL02 — Canonical regime

Parameters:

- N = 24.
- ε = 0.05.
- γ = 0.5.
- μ = 0.9.

Conservative certification bounds:

- Reconstruction radius: 2 × 10⁻⁹.
- Contraction upper bound: 0.166.
- Inclusion upper bound: 6.7 × 10⁻¹⁰.
- Minimum reconstructed edge lower bound: 0.000065.
- State separation lower bound: 0.0001.

Reported certification status: PASSED.

COL03 — Canonical regime

Parameters:

- N = 24.
- ε = 0.15.
- γ = 0.5.
- μ = 0.9.

Conservative certification bounds:

- Reconstruction radius: 2 × 10⁻⁹.
- Contraction upper bound: 0.026.
- Inclusion upper bound: 1.2 × 10⁻¹⁰.
- Minimum reconstructed edge lower bound: 0.000266.
- State separation lower bound: 0.00034.

Reported certification status: PASSED.

5. Aggregate results

Criterion| Reported result
Cases examined| 3
Successful interval certifications| 3
Failed certifications| 0
Canonical collisions| 2
Noncanonical collisions| 1
Strict contraction| Satisfied
Strict interval inclusion| Satisfied
Edge positivity| Satisfied
State separation| Satisfied

6. Mathematical consequences

The reported interval certifications establish the existence of distinct admissible relational states sharing an identical dynamic image in the examined parameter regimes.

Consequently:

1. The relational operator is not universally injective.
2. Non-injectivity can occur within canonical parameter regimes.
3. Unique reconstruction of the initial state is not universally guaranteed.
4. Identical future evolution does not necessarily imply identical initial states, under a deterministic single-valued evolution.
5. A complete classification of injective and non-injective regimes remains open.

These conclusions are restricted to the mathematical operator and parameter regimes examined.

7. Relation to quotient dynamics

Distinct relational states are not necessarily inequivalent under a symmetry group.

Therefore, non-injectivity in the original relational space does not automatically establish non-injectivity in the quotient space.

A separate verification must establish that the colliding states belong to different symmetry orbits.

The corresponding quotient verification is addressed by the dedicated quotient audit.

This certificate does not replace that verification.

8. Reproducibility

Associated computational artifacts:

- "collision_interval_certificate.py"
- "collision_interval_results.json"
- "collision_interval_results_summary.json"
- "verify_quotient.py"
- "RECOVERABILITY_SHA256.txt"

The complete interval result file contains the numerical enclosures and state vectors required for detailed verification.

The summary JSON preserves the principal certification outcomes but deliberately omits the complete numerical vectors.

The present document is a documentary certificate summary and does not replace the original computational certificate.

Independent reproduction requires the complete computational artifacts and their corresponding dependencies.

9. Limitations

The present certificate does not establish:

- Universal non-injectivity for all parameter regimes.
- A complete classification of collision multiplicities.
- Universal non-injectivity in the quotient space.
- Physical or quantum information loss.
- Equivalence between Código Viajer, Pirámide-Parábola and TRCG.
- Independent validation using an alternative interval arithmetic library.

These questions remain subject to further mathematical investigation.

10. Scientific governance

- Level II: Retained.
- Level III: Open.
- λ: Reserved for the 4th Factor.
- Version 1.6: Isolated.
- Version 1.7: Isolated.
- Episode 44: Frozen.
- Post hoc rescaling: Prohibited.
- Independent mathematical correspondence: Required.

11. Final certification statement

The three reported interval certifications provide evidence of exact relational collisions under the specified mathematical hypotheses and parameter regimes.

Their full computational verification remains linked to the original interval artifacts.

Recoverability cannot be assumed from deterministic evolution alone.

Equivalence must be demonstrated, never presumed.

Status: INTERNAL CERTIFICATION REPORTED — INDEPENDENT VALIDATION PENDING.

Código Viajer — Pirámide-Parábola.

Relational convergence research programme.

November 2026.
