# Sweep #8360 — Singly Exponential Bound for Littlestone vs. Dual Littlestone Dimension (`arXiv:2611.26721`, Cycle #580)

- **Date:** 2026-12-05
- **Paper:** *Littlestone Dimension and Its Dual*, `arXiv:2611.26721` (`cs.LG / cs.DM / Combinatorics & Online Learning`)
- **Contribution:** [#8076 — `contributions/2026-12-05_littlestone_dimension_dual/NOTE.md`](../contributions/2026-12-05_littlestone_dimension_dual/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8390` | **Lemma ID:** `LEM-2026-12-05-333315939`
- **Verification:** **CLEAN PASS** — 119/119 exact checks passed (`SEQ_CHECKS=25`, `FINITE_CLASS_CHECKS=94`) (SHA-256 `fa8e0edce7580a390a6361e9b715125a40e5624ef56f7b97087a87c04fb8a7e0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact integer/rational Tree Ramsey recurrence `N_{j+1} = 3 N_j - 1 = (3^{j+1}+1)/2`, finite-class tightness (`{0,1}^{2^d}` gives `Ldim = 2^d`, `Ldim* = d`), and Dichotomy Lemma checks (`TOTAL_CHECKS=119`).
- Verified 20 zero-axiom constructive Lean 4.36 theorems (`LittlestoneDimensionDual`) proving `2*(N_j - 1) = 3^{j+1} - 1`, `N_{j+1} = N_j + (2*N_j - 1)`, strict inequality `2*(N_{2d} - 1) < 3 * 9^d`, and Dichotomy arithmetic.
