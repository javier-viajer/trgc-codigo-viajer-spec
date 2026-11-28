Variational inverse and KKT conditions
Version 1.0 — 2026-11-28. Phase V.
Domain and operator
Let $N\ge2$, $m=N(N-1)/2$, $C>0$, $g_i>0$, $\gamma>0$. The state is a symmetric nonnegative zero-diagonal matrix with upper-edge mass $C$. Write $d_{ij}=g_i g_j$, $a_{ij}=v_i v_j$, where $v$ is a nonnegative unit Perron vector. Set $Z(a)=\sum(d_{ij}a_{ij})^\gamma$, $H=C(d a)^\gamma/Z$, and $\Phi=(1-\mu)R+\mu H$. For multiple Perron eigenvalues use a correspondence unless a selection is specified. The inverse below concerns $0<\mu<1$.
Convex reduction
Given target $T$, define $F(a)=\sum d_{ij}^\gamma a_{ij}^{\gamma+1}/(\gamma+1)$. Let $\mathcal A$ be the set of nonnegative upper-edge vectors of PSD trace-one matrices. This is compact and convex. For $\tau>0$, maximize $\langle T,a\rangle-\tau F(a)$ over $\mathcal A$. Strict concavity gives a unique edge vector (not necessarily unique diagonal).
Any preimage with Perron vector $v$ solves this problem for $\tau=\mu C/Z(a)$. Indeed $T-\tau\nabla F(a)=(1-\mu)R$ and Rayleigh's principle gives the supporting inequality on $\mathcal A$.
With $s=\tau^{1/\gamma}$ and $X=sY$, the equivalent problem is to maximize $J(X)=\sum T_{ij}X_{ij}-F(X_{\rm off})$ subject to $X\succeq0$, $\operatorname{tr}X=s$, $X_{ij}\ge0$ for $i<j$. Define $B_{ij}=T_{ij}-d_{ij}^\gamma X_{ij}^\gamma$ with zero diagonal.
KKT system
Slater holds for $s>0$ (a positive definite matrix with strictly positive off-diagonal entries exists). There are $\eta\in\mathbb R$ and a symmetric zero-diagonal $P$ with $P_{ij}\ge0$ such that
$$Y=\eta I-(B+P)/2\succeq0,\quad YX=0,\quad P_{ij}X_{ij}=0.$$
These conditions are sufficient by concavity and necessary by Slater. If $B$ is nonnegative irreducible, Rayleigh maximization implies $X=s vv^T$ for its positive unit Perron vector: the first-order condition makes $X$ a maximizer of the linear functional defined by $B$, and the unique top eigenspace is one-dimensional. Then $P=0$ and $2\eta=\rho(B)$.
Scalar closure and admissibility
Define $\Psi(s)=\sum d_{ij}^\gamma X_{ij}(s)^\gamma$. The off-diagonal optimizer depends continuously on $s>0$ by compactness after rescaling to trace one. It tends to zero at $s=0$. For sufficiently large $s$, the unconstrained edge maximizer $X_{ij}=T_{ij}^{1/\gamma}/d_{ij}$ is feasible by adding a large diagonal; hence $\Psi=C$. A root of $\Psi(s)=\mu C$ exists by continuity. A root yields a preimage $R=B/(1-\mu)$ if $B$ is nonnegative irreducible; otherwise admissibility and the Perron selection must be checked separately. No uniqueness of scalar roots is claimed.
The optimal value as a function of $s$ is concave by mixing feasible matrices and nondecreasing by adding diagonal mass. Its KKT multiplier $\eta$ is a supergradient, hence nonincreasing along differentiable branches. For admissible irreducible roots this orders the Perron radii. It does not establish monotonicity of $\Psi$.
Limits
At $\mu=0$ the inverse is identity. At $\mu=1$ the above reconstruction divides by zero and is not applicable. See triangular theorem and certified collisions.
Governance
Nivel II retenido · Nivel III abierto · λ reservado al 4º Factor · v1.6 y v1.7 aisladas · Episodio 44 intacto. No se afirma equivalencia física con TRCG.
