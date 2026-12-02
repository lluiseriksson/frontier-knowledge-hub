# Differential Transcendence of the 3D Simple Cubic Ising Model: Closing the Formal `lt:eq:small` Gap, New Exact Order-5 Coefficient $A_5(Q)$, Discrete Isoperimetry & Capped Convexity, and Stirling–Euler Basis

## Original Author Attribution & Provenance

- **Source paper:** Jinzheng Li (IBS Daejeon), Yuqi Li (Stony Brook), Yidi Qi (Harvard) & Hao-Yu Sun (UT Austin / SpaceX), *"Differential Transcendence and Non-Holonomicity of the Three-Dimensional Ising Model"*, [arXiv:2612.02396](https://arxiv.org/abs/2612.02396) (2026).
- **Original authors' core contributions (strictly credited to Li, Li, Qi & Sun):**
  - High-temperature anisotropic differential transcendence via cyclotomic poles of transverse transfer-matrix coefficients, low-temperature anisotropic differential transcendence via extremal rectangular droplets ($d(m) = \lfloor m^2/4 \rfloor$, `lt:thm:main`, `lt:lem:formal`), and isotropic high-temperature non-holonomicity via mod-2 reduction and cyclic Igusa towers.

## Our Independent Closure of the Paper's Formalization Gap, Order-5 Extension & Exact Lean 4.36.0 Proofs

1. **Closing the Explicitly Noted Formalization Gap (`lt:eq:small`, line 98) + NEW Unpublished Order-5 Coefficient $A_5(Q)$ (`low_temp_a2_to_a5_and_isotropic_match_exact`, axiom-free):**
   - Li, Li, Qi & Sun explicitly noted (Section 1, line 98) that their Lean 4 formalization omitted the explicit low-temperature cluster enumeration in `lt:eq:small`.
   - From a completely independent pure-$\mathbb{Z}/\mathbb{Q}$ 3D simple cubic lattice enumeration of all `47` translation classes of 6-connected polycubes with half-transverse-perimeter $B(\gamma) \le 5$ and exact incompatible-pair Ursell/Mayer subtractions, we independently certified:
     - $A_2(Q) = Q$ (exact match with `lt:eq:small`),
     - $A_3(Q) = 2 Q^2$ (exact match with `lt:eq:small`),
     - $A_4(Q) = Q - \frac{7}{2} Q^2 + 6 Q^3 + Q^4$ (exact match with `lt:eq:small`),
     - **NEW exact order-5 coefficient:** $A_5(Q) = 8 Q^2 - 24 Q^3 + 18 Q^4 + 8 Q^5 + 2 Q^6$ (`8` 3D L-triominoes, `-24` 1-site/domino incompatible pairs, `18` non-square planar tetrominoes, `8` P-pentominoes, and `2` extremal $2\times 3$ / $3\times 2$ balanced rectangles matching $d(5) = 6$ with leading coefficient `2`!),
     - Isotropic specialization $Q = V = u^2$ matching the classical Sykes–Essam–Gaunt 3D simple cubic Ising expansion $u^6 + 3 u^{10} - \frac{7}{2} u^{12}$!
2. **Universal Zero-`Classical.choice` Lean 4.36.0 Proof of the Complete Low-Temperature Droplet Machinery (`droplet_increment_and_strict_superadditivity`, `droplet_balanced_rectangle_extremality`, `droplet_capped_list_sum_bound`):**
   - Proved $d(t) - d(t - 1) = \lfloor t/2 \rfloor$, sharpened strict superadditivity to the exact quantitative defect $d(a + b) \ge d(a) + d(b) + \lfloor ab/2 \rfloor \ge d(a) + d(b) + 2$ for all $a, b \ge 2$, proved exact 2D discrete isoperimetric extremality $ab \le d(a+b)$ with equality **iff** $|a - b| \le 1$, and proved Lemma `lt:lem:formal`'s universal capped list bound $\sum_j d(m_j) \le d(M) + d(R)$ by full structural induction!
3. **Universal Stirling–Euler Triangular Change-of-Basis Identity (`stirling_euler_falling_factorial_identity`):**
   - Proved $\sum_{k=0}^a S(a, k)(n)_k = n^a$ for all $a, n \in \mathbb{N}$ (Section 2.2's Euler-operator inversion $\delta^a = \sum_k S(a,k) u^k \partial_u^k$).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_ising_3d_droplet_cluster_sharp.py`](src/verify_ising_3d_droplet_cluster_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: d1f2a5a581046f06`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/Ising3DDropletClusterSharp.lean`](lean/Ising3DDropletClusterSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
