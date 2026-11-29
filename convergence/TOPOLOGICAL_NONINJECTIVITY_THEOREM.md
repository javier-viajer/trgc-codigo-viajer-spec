TOPOLOGICAL NON-INJECTIVITY THEOREM

1. Identification

- Project: Código Viajer — Pirámide-Parábola.
- Phase: V — Recoverability.
- Version: 1.0.
- Method: Topological orientation and quotient dynamics.

2. Relational domain

Let Ω_N denote the interior of the normalized relational simplex of symmetric zero-diagonal matrices with strictly positive off-diagonal entries.

Its dimension is:

d = N(N − 1)/2 − 1.

Consider the relational operator:

Φ(R) = (1 − μ)R + μH(R),

where the parameters satisfy:

- N ≥ 4.
- g_i > 0.
- γ > 0.
- 0 < μ < 1.

The Perron eigenvalue is simple throughout Ω_N. Consequently, the relational operator is continuously differentiable in the interior.

3. Orientation theorem

Let U be a connected open subset of a finite-dimensional oriented affine space.

Let F: U → U be continuously differentiable.

If there exist regular points x and y satisfying:

det DF(x) > 0,

det DF(y) < 0,

then F is not injective.

Proof

If F were injective, invariance of domain would imply that F is a homeomorphism onto its open image.

A homeomorphism between connected oriented domains has constant orientation.

At regular points, the local orientation agrees with the sign of the Jacobian determinant.

Opposite determinant signs contradict constant orientation.

Therefore F is not injective.

QED.

4. Symmetry-fixed subsets

Let G be a subgroup of node permutations acting on relational matrices by simultaneous permutation of rows and columns.

For N ≥ 4, every nonidentity node permutation induces an edge permutation whose fixed subspace has codimension at least two.

Proof

Let σ be a nonidentity permutation and choose a node a such that σ(a) = b ≠ a.

Choose two distinct nodes c and d outside {a,b}.

The edges {a,c} and {a,d} are distinct and do not contain b.

Their images under σ are distinct and contain b.

Thus the original two edges and their images are four distinct edges.

The fixed-point conditions impose at least two independent coordinate equalities.

These equalities remain independent on the normalized affine simplex.

Therefore the fixed subspace has codimension at least two.

QED.

5. Connected free locus

Define:

Ω_N* = Ω_N minus the union of the fixed subsets of all nonidentity elements of G.

Because G is finite, the excluded subsets form a finite union of affine subsets of codimension at least two.

Their complement in the open convex simplex is dense and path-connected.

Every state in Ω_N* has trivial stabilizer.

6. Quotient non-injectivity theorem

Assume that Φ is equivariant under G.

Suppose that the tangent Jacobian determinant of Φ takes strictly positive and strictly negative values in Ω_N.

Then the induced operator on Ω_N/G is not injective.

Moreover, there exist states R and S satisfying:

- R ≠ S.
- R and S belong to different G-orbits.
- Φ(R) = Φ(S).

Proof

Assume that every exact collision occurs between states belonging to the same G-orbit.

For every state in Ω_N*, choose a sufficiently small open neighborhood disjoint from its nonidentity translates.

Within this neighborhood, equality of dynamic images implies equality of states.

Consequently, Φ is locally injective throughout Ω_N*.

By invariance of domain, Φ is a local homeomorphism on Ω_N*.

Its local orientation is therefore constant because Ω_N* is connected.

By continuity of the determinant and density of Ω_N*, strictly positive and strictly negative determinant values also occur within Ω_N*.

This contradicts constant local orientation.

Therefore an exact collision between different G-orbits must exist.

Equivariance ensures that the induced quotient operator is well defined.

The existence of the inequivalent collision establishes quotient non-injectivity.

QED.

7. Positive orientation at the uniform state

At the uniform relational state, the Perron eigenvector is uniform.

The derivative of the normalized Perron-product update admits a reduced representation involving positive semidefinite matrices.

In particular, the derivative of H has nonnegative real spectrum at the uniform state.

Therefore the tangent derivative:

DΦ = (1 − μ)I + μDH

has strictly positive determinant for 0 < μ < 1.

This conclusion holds for positive heterogeneous nodal weights.

Consequently, a single certified negative determinant at another interior state is sufficient to establish non-injectivity.

8. Certified applications

Existing interval arithmetic results provide negative normalized determinant bounds for the following regimes:

N| ε| γ| μ| Conservative interval
4| —| 5| 0.9| [-45716, -45712]
4| —| 5| 0.2| [-24.470, -24.469]
24| 0.05| 0.5| 0.9| [-2.10e20, -2.09e20]
24| 0.15| 0.5| 0.9| [-8.59e20, -8.58e20]
24| 0.165| 10| 0.2| [-8668, -8665]

The normalized determinant differs from the tangent determinant by a strictly positive factor.

Its sign therefore determines the orientation of the relational operator.

9. Computational dependencies

The theorem uses the existing determinant certification artifacts:

- injectivity_interval_certificate.py
- injectivity_interval_results.json
- final_recovery_controls.py
- final_recovery_controls.json
- can05_certify.py
- can05_interval_results.json

Explicit pairwise collision certification is not required for the existential conclusion.

The file collision_interval_results.json remains complementary computational evidence.

10. Mathematical consequences

Under the stated hypotheses:

1. The relational operator is not universally injective.
2. Non-injectivity persists in the examined canonical regimes.
3. Non-injectivity can occur for μ = 0.2.
4. Non-injectivity persists after quotienting by compatible node-permutation symmetries.
5. Distinct symmetry classes can produce exactly identical dynamic images.
6. Unique reconstruction of the initial relational state is not universally guaranteed.

11. Scope and limitations

This theorem establishes existence rather than explicit identification of colliding states.

It does not establish collision multiplicities, global parameter thresholds or universal non-injectivity.

The quotient result is restricted to compatible node-permutation groups.

The theorem does not automatically extend to arbitrary continuous symmetry groups.

Existing interval certificates remain necessary to substantiate the computational applications.

Independent interval-library validation remains pending.

No physical information-loss claim is made.

No equivalence with TRCG is presumed.

12. Scientific governance

- Level II: Retained.
- Level III: Open.
- λ: Reserved for the 4th Factor.
- Versions 1.6 and 1.7: Isolated.
- Episode 44: Frozen.
- Post hoc rescaling: Prohibited.

13. Final statement

Topological orientation provides an independent mathematical route to existential relational non-injectivity.

The conclusion remains valid in the quotient space under the specified symmetry hypotheses.

Explicit collision vectors constitute complementary evidence rather than a necessary premise of this theorem.

Equivalence must be demonstrated, never presumed.

Código Viajer — Pirámide-Parábola.

November 2026.
