# Sweep #4713 — Fast Exact Local-Quench Dynamics via Toeplitz Principal Minors (`arXiv:2612.04961`, Cycle #339)

- **Date:** 2026-12-04
- **Paper:** *Fast Exact Local-Quench Dynamics via Toeplitz Principal Minors*, `arXiv:2612.04961` (`cond-mat.str-el` / `quant-ph`)
- **Contribution:** [#4611 — `contributions/2026-12-04_toeplitz_local_quench/NOTE.md`](../contributions/2026-12-04_toeplitz_local_quench/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4738` | **Lemma ID:** `LEM-2026-12-04-333315699`
- **Verification:** **CLEAN PASS** — pure-stdlib $\mathbb{Q}[i]$ exact verifier `OVERALL: ALL PASS` (SHA-256 `aad804e2005df12be931a50191841a7e2b8aa0c321a6ddc42e04ac8007371827`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Block-Triangular Active-Sector Reduction (`eq:contour_det`–`eq:projected_det`):** Exact $\mathbb{{Q}}[i]$ evaluation ($N_s=4, p=2, m=6$, Cayley nodes $z_\lambda = (1 - i\Delta t\,\epsilon_\lambda)^{-1}$) confirms $\det(I - K G_0) = \det T_m$ identically.
2. **Block Levinson–Trench–Wiggins Leading Principal Minors (`eq:bordering`–`eq:det_update`):** Verified $T_s\mathbf{{f}}_s=\widehat{{I}}_1$, $T_s\mathbf{{b}}_s=\widehat{{I}}_s$, boundary-residual cancellation (`T14`–`T15`), and exact agreement of $D_{{l+1}} = D_l / \det[(\mathbf{{b}}_{{l+1}})_{{l+1}}]$ against direct determinants $\det T_l$ for all $l=1,\dots,6$.
3. **Mode-Space Generating Function & Complexity Separation (`T1`–`T13`, `T16`–`T20`):** Verified closed recursion of $(F_s(\epsilon_\lambda), E_s(\epsilon_\lambda))$ across all eigenmodes and steps $1\le s < m$, plus formal Lean proofs of $2\sum_{{s=1}}^m s = m(m+1)$ and $O((Jt_{{\max}})^4) \to O((Jt_{{\max}})^3)$ reduction.
