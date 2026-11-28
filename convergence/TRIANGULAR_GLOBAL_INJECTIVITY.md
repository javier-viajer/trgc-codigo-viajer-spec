Triangular global injectivity
Version 1.0 — 2026-11-28. Analytical proof, N=3.
Theorem
For every positive weight vector, $\gamma>0$ and $0\le\mu\le1$, the operator defined in VARIATIONAL_INVERSE_KKT.md is injective on the closed triangular simplex. Normalize mass to one without loss of generality.
Perron coordinates
Label each edge by its opposite vertex, $r_i=R_{jk}$. Put $p_i=v_i^2$. In the interior, $0<p_i<1/2$, $\sum p_i=1$, because the Perron equations give $R_{jk}v_jv_k=\rho(1-2p_i)/2$. Conversely every such p gives
$$r_i=\frac{\sqrt{p_i}(1-2p_i)}{\sum_j\sqrt{p_j}(1-2p_j)},\qquad h_i=\frac{g_i^{-\gamma}p_i^{-\gamma/2}}{\sum_jg_j^{-\gamma}p_j^{-\gamma/2}}.$$
These formulas and simple Perron eigenvalue dependence give a smooth diffeomorphism between the two open triangles. The map p to h is also a diffeomorphism onto its image: ratios recover p uniquely and its differential is nonsingular on the tangent plane. Both p-to-r and p-to-h have positive determinant: their signs are constant on the connected domain, and at uniform p the first differential is a negative scalar on the tangent plane, while the second is a negative scalar times a positive definite covariance restricted to that plane. Thus $\det DH(r)>0$.
Interior regularity: independent trace proof
For distinct i,j and remaining k, the Perron equations imply
$$(\rho+r_k)(v_i-v_j)=v_k(r_j-r_i),\quad (\rho-r_k)(v_i+v_j)=v_k(r_i+r_j).$$
Along the edge-transfer direction $e_i-e_j$, keep $r_k$ fixed. The function $\rho$ is convex in the transfer coordinate and even about $r_i=r_j$ (by permutation symmetry and Rayleigh's principle). Consequently it is nondecreasing with $|r_i-r_j|$. Since $\rho>r_k$, the ratio
$$\frac{v_i-v_j}{v_i+v_j}=\frac{r_j-r_i}{r_i+r_j}\frac{\rho-r_k}{\rho+r_k}$$
is strictly decreasing with derivative strictly negative: the derivative of the first factor is strictly negative, and the second factor is positive and nondecreasing with the absolute imbalance. Therefore $D_{e_i-e_j}\log(v_i/v_j)<0$.
Writing $C_h=\operatorname{diag}(h)-hh^T=\sum_{i<j}h_i h_j(e_i-e_j)(e_i-e_j)^T$, we have $DH=-\gamma C_h D_r\log v$. Its trace on the tangent plane equals its ambient trace using any smooth extension (the image is tangent), hence
$$\operatorname{tr}{\mathcal T}DH=-\gamma\sum{i<j}h_i h_j D_{e_i-e_j}\log(v_i/v_j)>0.$$
Together with $\det_{\mathcal T}DH>0$ this gives
$$\det_{\mathcal T}D\Phi=(1-\mu)^2+\mu(1-\mu)\operatorname{tr}{\mathcal T}DH+\mu^2\det{\mathcal T}DH>0.$$
This proof avoids reliance on the earlier expanded mixed-coefficient formula.
Boundary and degree
Perron is simple everywhere on the closed triangle (connected support, or one positive edge with an isolated vertex). The operator is continuous and fixes vertices. On the side $R_{12}=x,R_{13}=1-x,R_{23}=0$, the Perron vector is $(1,x/\rho,(1-x)/\rho)/\sqrt2$, with $\rho=\sqrt{x^2+(1-x)^2}$. The output component $\Phi_{12}$ increases strictly: $h_3$ increases since both ratios $h_1/h_3$ and $h_2/h_3$ decrease. Each side is therefore simple.
On the open side $r_i=0$, $p_i=1/2>p_j$, so for $\mu>0$, $g_i^\gamma\Phi_i<g_j^\gamma\Phi_j$. On the open side $r_j=0$ the inequality reverses. Distinct open sides cannot intersect. Their images are interior and cannot meet a vertex. Thus the boundary image is a Jordan curve J (identity for $\mu=0$).
By the boundary formula for Brouwer degree, the degree is zero outside J and has absolute value one inside J. Every interior preimage contributes +1 by the interior determinant. Hence there is exactly one preimage inside the bounded region and none outside. No interior point can map to J: local openness would give an image outside J. Boundary injectivity completes the proof. The map is a homeomorphism onto its image by compactness.
Consequences
Every finite iterate is injective. Equivariance implies injectivity on every admissible permutation quotient: if outputs are related by P, injectivity gives the same relation between inputs. Asymptotic convergence to a common attractor is not excluded; no uniform inverse conditioning is asserted. The proof does not extend automatically to N>=4.
Governance
Nivel II retenido · Nivel III abierto · λ reservado al 4º Factor · v1.6 y v1.7 aisladas · Episodio 44 intacto. No se afirma equivalencia física con TRCG.
