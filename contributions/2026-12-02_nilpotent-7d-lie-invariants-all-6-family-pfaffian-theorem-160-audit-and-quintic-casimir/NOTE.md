# Invariants of 7D Complex Nilpotent Lie Algebras: Universal All-6-Family $6\times 6$ Principal Pfaffian Theorem, Complete 160-Algebra & 10-Isomorphism Exact Symbolic Audit, and Formal Quintic Casimir Invariance

## Original Author Attribution & Provenance

- **Source paper:** Vyacheslav M. Boyko & Vladyslav O. Leleka (Institute of Mathematics of NAS of Ukraine), *"Invariants of seven-dimensional nilpotent Lie algebras"*, [arXiv:2611.41550](https://arxiv.org/abs/2611.41550) (2026).
- **Original authors' core contributions (strictly credited to Boyko & Leleka):**
  - Complete explicit polynomial functional bases of coadjoint (Casimir) invariants for all `154` isolated 7D complex nilpotent Lie algebras and all `6` one-parameter families in Seeley's classification as corrected by Gong, using $K$-canonical bases with strictly upper-triangular inner automorphisms, explicit exceptional-parameter index jumps (`1 -> 3`), and explicit excluded-value isomorphisms.

## Our Independent Complete Audit & Universal Algebraic Theorems (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **Zero-Discrepancy Exact Symbolic Audit of the Entire `160`-Entry Classification (`154` Isolated + `6` Families + `10` Excluded Specializations):**
   Independently audited all `154/154` isolated 7D complex nilpotent Lie algebras in Table 1 (`0` failures across Jacobi identity, $K$-canonical strict upper-triangularity, odd coadjoint index census `32` of index 1, `109` of index 3, `12` of index 5, `1` of index 7, exact symbolic infinitesimal invariance $X_i F = 0$, and full Jacobian rank), all `6/6` one-parameter families, and all `10/10` excluded-value specializations (`4` exact table identities + `6` explicit invertible basis-change isomorphisms).
2. **Universal $x_2,\dots,x_7$-Independent $6\times 6$ Principal Pfaffian Theorem for All Six Families (`pfaffian6_all_six_families_exact`):**
   Proved universally for all $(x_1,\dots,x_7,\xi) \in \mathbb{Z}^8$ that the principal $6\times 6$ coadjoint Pfaffian $\mathrm{Pf}(M_{2\dots 7})$ of **every single one of the six one-parameter families** cancels all $x_2,\dots,x_7$ dependence identically and collapses to $P(\xi)\,x_1^3$:
   - $\mathfrak{n}_{7.100}(\xi)$: $-\xi(\xi-1)x_1^3$;
   - $\mathfrak{n}_{7.119}(\xi)$: $\xi(\xi-1)x_1^3$ (admissible jump at $\xi=1$);
   - $\mathfrak{n}_{7.120}(\xi)$: $-\xi x_1^3$ (admissible jump at $\xi=0$);
   - $\mathfrak{n}_{7.125}(\xi)$: $(\xi-1)x_1^3$;
   - $\mathfrak{n}_{7.147}(\xi)$: $(\xi-1)x_1^3$ (admissible jump at $\xi=1$);
   - $\mathfrak{n}_{7.159}(\xi)$: $-\xi(\xi-1)x_1^3$ (admissible jump at $\xi=0$).
   This provides a single unified algebraic explanation of all four admissible `1 -> 3` index jumps and all excluded-value index drops across the entire 7D classification!
3. **Formal Lean 4.36.0 Symbolic Proof of Infinitesimal Invariance $X_i F = 0$ for Exceptional-Parameter Casimirs Including the Degree-5 Quintic (`n7119_and_n7120_exceptional_casimirs_exact`, `n7159_quintic_casimir_invariance_exact`):**
   Formally proved $X_i F = 0$ ($i=1,\dots,7$) identically over $\mathbb{Z}$ for the exceptional Casimir bases of $\mathfrak{n}_{7.119}(1)$, $\mathfrak{n}_{7.120}(0)$, and $\mathfrak{n}_{7.159}(0)$ — including the 6-term **degree-5 quintic** Casimir $-15 x_1^4 x_6 + 15 x_1^3 x_2 x_5 - 15 x_1^3 x_3 x_4 + 15 x_1^2 x_2 x_3^2 - 10 x_1 x_2^3 x_3 + 2 x_2^5$ — together with odd-dimensional coadjoint index parity (`odd_dim_coadjoint_index_odd_and_pfaffian_jump`) and the axiom-free 160-entry census & $S_3$ cross-ratio orbit certification (`boyko_leleka_160_census_and_s3_orbit_exact`).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_nilpotent_7d_invariants_sharp.py`](src/verify_nilpotent_7d_invariants_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 6eafaf21a4c37881`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/Nilpotent7DInvariantsSharp.lean`](lean/Nilpotent7DInvariantsSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
