APICAL STATISTICS — Phase VI

Internal numerical campaign completed; independent replay and canonical source verification pending.

Protocol

24 nodes, 276 edges, mass 1, apex indices 5,11,17,23. Phi=(1-mu)R+mu H, H normalized products (g_i v_i g_j v_j)^gamma, g_i=(1-epsilon*(1+i%6))^(-1/2). Seed 20261129; 900 shared initial states, 300 each symmetric Dirichlet alpha 0.1,1,10; mu=0.2; 1000 iterations; L1 residual ||H-R|| < 1e-9. Random four-node labels drawn once per trajectory and shared across regimes.

Results

gamma| epsilon| endpoint apex mass| tolerance count| edge-like counts 0/1/2 apex
0.5| 0| 0.16666667| 900| [0, 0, 0]
0.5| 0.05| 0.17853921| 900| [0, 0, 0]
0.5| 0.15| 0.28086529| 900| [0, 0, 0]
0.5| 0.165| 0.48112872| 900| [0, 0, 0]
1| 0| 0.16666667| 382| [0, 0, 0]
1| 0.05| 0.34062532| 0| [0, 0, 0]
1| 0.15| 1.00000000| 900| [0, 0, 0]
1| 0.165| 1.00000000| 900| [0, 0, 0]
1.5| 0| 0.16092593| 876| [10, 12, 0]
1.5| 0.05| 0.64397432| 772| [9, 16, 2]
1.5| 0.15| 0.97282220| 894| [3, 36, 149]
1.5| 0.165| 0.99944444| 900| [0, 1, 85]
2.5| 0| 0.16407407| 900| [489, 200, 15]
2.5| 0.05| 0.52444444| 900| [248, 354, 270]
2.5| 0.15| 0.86611111| 900| [52, 135, 426]
2.5| 0.165| 0.98833333| 900| [2, 17, 544]
5| 0| 0.16333333| 900| [624, 258, 18]
5| 0.05| 0.40444444| 900| [338, 396, 166]
5| 0.15| 0.81222222| 900| [98, 142, 660]
5| 0.165| 0.94944444| 900| [13, 65, 822]
10| 0| 0.16111111| 900| [626, 258, 16]
10| 0.05| 0.37277778| 900| [363, 403, 134]
10| 0.15| 0.79722222| 900| [110, 145, 645]
10| 0.165| 0.92888889| 900| [22, 84, 794]

21600 records; 20024 tolerance satisfied; 1576 unresolved. Edge-like means residual passes and maximum edge > 1-1e-7; other endpoints are not classified as exact attractors. All 18 heterogeneous regimes show positive paired endpoint contrasts against random labels under stratified approximate Bonferroni intervals; homogeneous controls include zero. This is not a proof of asymptotic dominance. At epsilon=.05 gamma=1 no trajectory passed tolerance. Stronger gamma does not monotonically increase endpoint apex mass. Initial dispersion matters especially for gamma>1. No structural layer ablation or explicit permuted-weight rerun was performed. Random labels are an observational null; exchangeability gives equivalence in distribution to random weight assignment relative to fixed labels, not a paired dynamical intervention. No physical or TRCG equivalence claimed.

Reproduction

Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0 (audit environment). Run in a copy: python apical_campaign.py then python apical_statistics_audit.py. Raw JSONL is large and may be archived outside GitHub; summary alone cannot replay the audit. No full independent rerun or interval certification performed.

Level II retained; Level III open; lambda reserved; v1.6/v1.7 isolated; Episode 44 frozen; no post hoc rescaling.
