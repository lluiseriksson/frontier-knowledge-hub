# Catalan-Ballot Closed-Form Formula for Higher-Depth Brooms $\mathsf{B}_{d, k}$ (Resolving Open Question 8.2 for $d = 3, 4$ and All Fixed $d$), Non-Hook Prime Obstructions & First-Principles Spine Verification for `arXiv:2611.39188`

**Target paper:** Minh-Chau Bach, Hyunseo Cho, Xiang Lu & Luka Todorovic, *"Chains of Maximum Length in Ornamentation Lattices"* (`arXiv:2611.39188`).

## Executive Summary of New Results Beyond the Paper

1. **Resolution of the First Open Cases ($d = 3, 4$, and Fixed-$d$ Structure) of Open Question 8.2 (`q:broom-hook`):**
   - Bach–Cho–Lu–Todorovic establish explicit formulas for $\#\mathrm{ML}(\mathsf{B}_{d, k})$ only for $d \le 2$ (Corollaries 6.6 & 7.6), leaving $d \ge 3, k \ge 2$ open.
   - **New Catalan-Ballot Broom Theorem (All $d \ge 1, k \ge 0$):**
     - The handle column $C_{u_d} = \{(0, u_d) \prec \dots \prec (d-1, u_d)\}$ partitions every linear extension of $\mathcal{X}(\mathsf{B}_{d, k})$ into $d$ gaps $G_1, \dots, G_d$.
     - The $k$ leaf chains $C_{v_1}, \dots, C_{v_k}$ are pairwise incomparable and interact only with $C_{u_d}$; each leaf's gap-length profile $(s_1, \dots, s_d)$ is a ballot tuple satisfying $\sum_{i=1}^r s_i \le r$ ($1 \le r \le d - 1$) and $\sum_{i=1}^d s_i = d + 1$, of which there are **exactly the Catalan number $C_d = \frac{1}{d+1}\binom{2d}{d}$** (`1, 2, 5, 14, 42` for $d = 1..5$)!
     - Moreover, $(d - 2, u_d)$ is the unique lower cover of $(d - 1, u_d)$ in $\mathcal{D}_{\delta_d}$, so the handle-interleaving count in the final gap satisfies **$h_{d-1} = 0$ universally for all $d \ge 2$**.
     - Consequently, for every fixed $d \ge 1$ and all $k \ge 0$, $\#\mathrm{ML}(\mathsf{B}_{d, k})$ admits the exact polynomial-time (`O(k^{2d-2})`) Catalan-ballot formula:
       $$\#\mathrm{ML}(\mathsf{B}_{d, k}) = \sum_{a_1, \dots, a_{d-1}} W_d(a_1, \dots, a_{d-1})\, a_1!\cdots a_{d-1}!\,\Bigl((d+1)k - \sum_{r=1}^{d-1} a_r\Bigr)!\; \bigl[x_1^{a_1}\cdots x_{d-1}^{a_{d-1}}\bigr]\, P_d(x_1, \dots, x_{d-1})^k.$$
   - **Explicit New Depth-3 Formula ($C_3 = 5$, $W_3(a_1) = a_1 + 2$):**
     $$\#\mathrm{ML}(\mathsf{B}_{3, k}) = \sum_{a=0}^k \sum_{b=0}^{2k} (a + 2)\, a!\, b!\, (4k - a - b)!\; [x^a y^b] \left(\frac{1}{24} + \frac{x}{6} + \frac{y}{6} + \frac{xy}{2} + \frac{y^2}{4}\right)^k,$$
     yielding the new exact sequence ($k = 0..5$): **`2, 12, 1736, 1383360, 3600586080, 23261007672000`**.
   - **Explicit New Depth-4 Formula ($C_4 = 14$, $12$ handle LEs):**
     Yields the new exact sequence ($k = 0..3$): **`12, 286, 278720, 2077598160`**.
   - Every single value for $d = 1..3$ ($k = 0..3$) and $\mathsf{B}_{4, 0}, \mathsf{B}_{4, 1}, \mathsf{B}_{4, 2}$ (`278,720`, `|X| = 20`) was cross-verified to the **exact integer** by first-principles order-ideal DP on $\mathcal{X}(\mathsf{B}_{d, k})$!

2. **Higher-Depth Prime Obstructions to Hook-Length Formulas:**
   - Extending the authors' `13 | 52` (`13 > H(B_{2,2}) = 9`) obstruction, our new formulas yield **`31 | 1736`** ($31 > 14 = H(\mathsf{B}_{3,2})$) and **`67 | 278720`** ($67 > 20 = H(\mathsf{B}_{4,2})$), proving no integer hook-length formula holds for $d = 3$ or $d = 4$ either.

3. **First-Principles Ornamentation-Lattice & Extremal Verification:**
   - Constructed $\mathcal{O}(\mathsf{Y})$ from scratch (`13` laminar ornamentations, `10` genetic = $\mathrm{Spine}(\mathcal{O}(\mathsf{Y})) \cong J(\mathcal{X}(\mathsf{Y}))$, `6` chains of max length `5`), verified all `44` Schur/Lemma 7.3 identities ($1 \le n \le 8, 0 \le q \le n$), and verified the Question 8.3 extremal transition: paths beat stars for $n = 3..5$, $\mathrm{Sp}(3,1,1) = 112 < 120 = \mathsf{S}_5 < 286 = \mathsf{P}_6$ at $n = 6$, and stars strictly beat paths for $7 \le n \le 15$.

## Verification Artifacts

- **Exact Zero-Float Verifier:** [verify_ornamentation_lattice_brooms_sharp.py](src/verify_ornamentation_lattice_brooms_sharp.py) — pure-stdlib exact $\mathbb{Z}/\mathbb{Q}$ verifier passing `python -W error` with `OVERALL: ALL PASS`.
  - Certificate: [ornamentation_lattice_brooms_sharp_cert.json](certificates/ornamentation_lattice_brooms_sharp_cert.json)
  - SHA-256: `bdd46a8cd34a93718d63544952839bb770c8b882a445abfac2fe66ef989b9e22`
- **Zero-Dependency Lean 4.36.0 Formalization:** [OrnamentationLatticeBroomsSharp.lean](lean/OrnamentationLatticeBroomsSharp.lean) — **20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
