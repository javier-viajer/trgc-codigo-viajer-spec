Certified relational collisions
Version 1.0 — 2026-11-28. Computer-assisted results.
Exact collapse at full update
For N=4, the uniform edge matrix and the matrix with upper edges (3,2,1,1,2,3)/12 both have mass one and equal row sums 1/2. They share the positive uniform Perron vector and hence the same H for any positive g and gamma. Embedding in higher dimensions gives the same conclusion. Alternatively, the positive regular family in N nodes has dimension $m-N$ for N>=3 and collapses at $\mu=1$. For N=24 this is 252 dimensions, not a count of information bits.
Partial-update certificates
Fix the first preimage a as exactly normalized rational edges. Certify its Perron eigenpair using sum-one normalization and enclose $T=\Phi(a)$. For the second preimage define $b(v)=(T-\mu h(v))/(1-\mu)$ and solve $b(v)v-\rho v=0$, $\sum v_i=1$. Here h is the mass-one normalized generator. For a box of radius r and approximate inverse P of the Jacobian, certify $q=\sup|I-PDF|\infty<1$ and $\eta+qr<r$, where $\eta=|PF(x_0)|\infty$. The contraction theorem gives a unique root in the box for the exact target. Positive v and b ensure Perron admissibility. Mass is exactly one by construction. Interval separation from a proves distinctness.
The following table summarizes stored certificates; decimal values are approximate summaries, not outward-rounded bounds. Exact interval strings and rational edges are authoritative.
ID
N
epsilon
gamma
mu
q (second box)
sorted-edge separation
COL01
4
None
5
0.9
0.0087558808
0.0015474099
COL02
24
0.05
0.5
0.9
0.16569648
0.00010047699
COL03
24
0.15
0.5
0.9
0.025901682
0.00034366502
COL04
24
0.165
10
0.2
0.39652616
2.2691505e-06
COL01 uses the heterogeneous weights stored in injectivity_certification_results.json; the other cases use four nodes per stratum, $g_j=(1-j\varepsilon)^{-1/2}$, j=1,...,6. Edge order is lexicographic i<j. Full coordinates and interval enclosures are in collision_interval_results.json and can06_07_col04.json.
Quotient and future trajectories
Sort the exact rational edges of a. Sort the lower and upper endpoints of the intervals for b separately; these bound every corresponding order statistic. A strictly positive separation at any index excludes every node permutation. Thus the four pairs are inequivalent even under the full permutation group, and give quotient collisions for every group under which the operator is equivariant. After a collision, all future deterministic iterates coincide wherever the operator is defined with the same selection. This is exact failure of initial-state recovery, not a claim about physical information destruction.
Orientation certificates
On the positive simplex a differentiable injective map cannot have opposite signs at regular points. At uniform R, the generator differential is a product of two PSD matrices (up to a positive factor), hence $D\Phi$ has positive determinant for $\mu<1$. Negative interval determinants at other states certify noninjectivity, without themselves giving explicit pairs. In particular the N=4 extreme case at gamma=5, mu=0.2 and the N=24 canonical case at epsilon=0.165, gamma=10, mu=0.2 have negative certified determinants. See the stored interval results.
Scope
Certificates use mpmath interval arithmetic and floating-point preconditioners whose validity is checked by interval contraction. Independent-library validation remains pending. See reproducibility.
Governance
Nivel II retenido · Nivel III abierto · λ reservado al 4º Factor · v1.6 y v1.7 aisladas · Episodio 44 intacto. No se afirma equivalencia física con TRCG.
