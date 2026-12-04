# Sweep #4690 — Uniform Subexponential $\mathsf{TC}^0$-Frege Refutations of CNFs (`arXiv:2612.06123`, Cycle #316)

- **Date:** 2026-12-04
- **Authors & Paper:** Yuya Uezato (CyberAgent / NII) & Sho Sonoda (RIKEN / CyberAgent), *Uniform Subexponential $\mathsf{TC}^0$-Frege Refutations of CNFs*, `arXiv:2612.06123` (`cs.CC` / `cs.LO`)
- **Contribution:** [#4588 — `contributions/2026-12-04_tc0_frege_subexp/NOTE.md`](../contributions/2026-12-04_tc0_frege_subexp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4713` | **Lemma ID:** `LEM-2026-12-04-333315676`
- **Verification:** Clean pass audit — pure-stdlib zero-float $\mathbb{Z}[t]$ determinant pencil & Bareiss fraction-free identity verifier `OVERALL: ALL PASS` (`78 ms`, SHA-256 `9c043563d1948ddf67fd04fe9a2cf0d4d1cf913102ce34a4e610b5d099491ed2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Cube Determinant Pencil & Degree Budget (`Section 6`, `Theorem 6.1`, `T1`–`T7`):** Independently reconstructed window polynomials $\phi_j$, layer operators $L_j$ ($67$ annihilations on $I_{j-1}$), exact $\bud(D) \in \{2,6,14,34,76,172\}$ ($\bud(D)^2 \le 4\cdot 4^D D$), exact $\det \tilde M(t)$ specializations at $t=1$, and Proposition 6.5 balanced row splitting.
2. **Global Atlas & Fraction-Free Prefix Bases (`Sections 7–9`, `Theorem 9.2`, `T8`–`T12`):** Certified cell bound $N \le M + 4\Delta K^2$, pigeonhole good direction, exact Bareiss/adjugate prefix bases $M_j B_j = \Delta_j I$, and all 32 transition-identity checks across incompatible layouts.
3. **Flat Square Lifting, Sparsification & Depth $\Dabs = 4546$ (`Sections 10–13`, `T13`–`T20`):** Verified non-recursive operation depth $c^* = 16 \implies \Dsp = 4544$ and clause-split $\Dabs = 4546$, occurrence-copy ($5$-occ, $\le 8|G|$), weak-sunflower sparsification ($g_k(n)=o(n)$), and `21` Comparator-checked declarations in `shosonoda/lean-cs`.
