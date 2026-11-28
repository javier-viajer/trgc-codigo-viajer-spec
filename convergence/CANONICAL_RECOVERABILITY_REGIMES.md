Canonical recoverability regimes
Version 1.0 — 2026-11-28.
Parameters and differential
N=24, 276 edges, tangent dimension 275, six strata of four nodes with $g_j=(1-j\varepsilon)^{-1/2}$, $0<\varepsilon<1/6$. This is the parametrization studied here; upstream physical correspondence is not established. Normalize mass to one. At a positive state let v be unit Perron, U an orthonormal basis of its orthogonal complement, $L=D_v(v_iv_j)U$, and $W=L(\rho I-U^TRU)^{-1}L^T$. Then $W\succeq0$, $E=\operatorname{diag}(1/(v_iv_j))$, $C_h=\operatorname{diag}(h)-hh^T$, and $DH=\gamma C_hEW$.
Sylvester's determinant identity reduces the orientation test to 23 dimensions. At mu=0.2 a real eigenvalue -4 of DH causes singularity. Absence of that eigenvalue alone does not imply global injectivity.
Regional guarantees
On a convex region with a fixed metric M, a uniform bound $\langle x,D\Phi x\rangle_M\ge c|x|_M^2$ for tangent x and c>0 implies injectivity and inverse Lipschitz constant at most 1/c by segment integration. In Euclidean metric it suffices that the symmetric part of DH is bounded below by -kappa with kappa<4 at mu=0.2.
On the tangent plane use $M_R=(C_h|{\mathcal T})^{-1}$, equivalently $\langle x,y\rangle{M_R}=\sum x_e y_e/h_e$. Then $\langle x,DH x\rangle_{M_R}=\gamma x^TEWx$. At uniform R, E=NI, giving positivity. Fixing M at that state and using continuity gives a convex neighborhood of injectivity for every mu<1. A variable metric alone does not imply global monotonicity.
If $v_i\ge v_0>0$, $v_{\max}/v_{\min}\le\chi$, and $\rho-\lambda_2\ge\delta_0>0$, put $K=[(1-\varepsilon)\chi^2/(1-6\varepsilon)]^\gamma$. Then $|C_h|\le\min(1/2,K/(K+275))$, $|L|^2\le2$. A sufficient regional bound is $2\gamma\min(1/2,K/(K+275))/(\delta_0v_0^2)<4$. It need not hold uniformly near reducibility.
Near spectral degeneracy
For a simple near-leading mode z, put $x_{ij}=z_iv_j+v_iz_j$ and $\delta=\rho-\lambda_2$. Then $W=xx^T/\delta+W_{reg}$. The rank-one singular term of DH has nonzero eigenvalue (when nonzero) $\gamma x^TC_hEx/\delta$. If its numerator tends to a strictly negative constant and the remainder stays bounded, a negative eigenvalue diverges. These are conditional asymptotic hypotheses, not a universal statement about degeneracies.
Fixed-state parameter exploration
The state in can05_interval_results.json at gamma=10 is held fixed in can06_07_col04.py. The scan uses 501 epsilon values from 0.001 to 0.1666 for each of 25 gamma/mu combinations. Roots are numerical sign-change brackets refined by Brent; tangencies and narrow windows may be missed. For mu=0.2:
gamma
detected crossings in epsilon
1.5
0.166384263
2.5
0.165678858
5
0.164216229, 0.166343056
10
0.163082737, 0.165578744
20
0.162618000, 0.164641282
A negative orientation at any state certifies noninjectivity if the sign is rigorously enclosed; numerical scans alone do not. Strict negative orientation defines an open parameter region by continuity. A positive sign at a fixed state does not prove global injectivity. The observed windows are not global thresholds and need not be monotone in epsilon, gamma or mu.
Classification
Certified noninjectivity: epsilon=0.165, gamma=10, mu=0.2 (explicit COL04); epsilon=0.05 and 0.15, gamma=0.5, mu=0.9 (COL02 and COL03). At epsilon=0.05 or 0.15, gamma>1, mu=0.2, global injectivity remains open despite favorable exploratory samples. No universal canonical injectivity theorem is claimed. See collisions.
Governance
Nivel II retenido · Nivel III abierto · λ reservado al 4º Factor · v1.6 y v1.7 aisladas · Episodio 44 intacto. No se afirma equivalencia física con TRCG.
