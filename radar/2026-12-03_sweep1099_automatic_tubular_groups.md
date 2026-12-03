# Frontier Radar — Sweep #1099: Automatic Tubular Groups — Strip Padding, Fortified Equitable Sets & Non-Hopfian One-Relator Core (`arXiv:2612.00638`)

- **Date:** 2026-12-03
- **Paper:** Daniel T. Wise (Weizmann Institute), *Automatic Tubular Groups* ([arXiv:2612.00638](https://arxiv.org/abs/2612.00638), `math.GR`)
- **Contribution:** `#1064` — [`contributions/2026-12-03_automatic_tubular_groups/NOTE.md`](../contributions/2026-12-03_automatic_tubular_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1122` | **Ledger ID:** `LEM-2026-12-03-14805`
- **Running Total:** **3,340 / 3,340** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Wise's Non-Hopfian Automatic Group $W$ & NEW Tight Max Padding Constant (`11`):** Verified supporting functionals $\ell_a, \ell_b, \ell_d$, unique strip coordinates, unit-carry bound $k \in \{-1,0,1\}$ (`1,512` checks), exact residue chains, motivating equal-length `4n` identity, AND proved the **NEW exact global maximum padding `11`** (attained at `(a, d)`, $\rho=0, n \le -1$ with tail-constancy threshold $|n| \ge 2$).
2. **General Exposed-Attachment Telescoping & Ambient Torsion:** Formalized `Lemma 1`, `Lemma 8` ($N(M-|s|)<M$), `Eq. (10)` telescoping delay $\sum|\Delta_i| \le C(k_m - k_1) \le CB$, and `Eq. (11)` cyclic-torsion intersection $D \mid k n_e \iff (D/n_e) \mid k$.
3. **Non-CAT(0) Automatic $K$, NEW Universal Brady–Bridson Dichotomy & Non-Hopfian $R_q$:** Verified $W$'s ray $t(1,1,3)$, $K$'s octagon exposure + norm `12` + parallelogram obstruction $16r < 18r$, **NEW universal fortified equitable set** $S_{p,q} = \{2(q-p)a, pa+b, pa-b\}$ (norm `2q` for ALL $1 \le p < q$) paired with **NEW universal unfortifiability proof for ALL $p \ge q$** (generalizing Gersten $B_{1,1}$), and `Corollary 18` Klein-bottle + Bézout non-Hopficity for all odd $q \ge 3$.
4. **Verification:** Python `ALL PASS` (`80 ms`, SHA-256 `5262703a375aefa417437785cff9ab8ac378144032be2604c4b73859e68e522d`) + Lean 4.36.0 `20/20` (`0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3` axiom-free `[]`).
