# Sweep #12448 — Isely-Valette (arXiv:2506.12640): Rieffel Projections in M_2(C(Y x S^1)) (`arXiv:2506.12640`, Cycle #1116)

- **Date:** 2026-12-06
- **Paper:** *Rieffel projections and 2-by-2 matrices*, `arXiv:2506.12640` (`math.KT`)
- **Contribution:** [#11653 — `contributions/2026-12-06_isely_valette_rieffel_projections/NOTE.md`](../contributions/2026-12-06_isely_valette_rieffel_projections/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12478` | **Lemma ID:** `LEM-2026-12-06-333316475`
- **Verification:** **CLEAN PASS** — 53 zero-float Prop-main1 & algebraic Bott projection checks pass (SHA-256 `738c6ff1ca83a4d7b40c7f2b6d63c278949ebf0b6df9ffbdb0177ce0ada5653d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact equality of Isely-Valette's algebraic Bott projection P_I(theta,phi) with its Fourier expansion X1^* e^{-i phi} + X0 + X1 e^{i phi} over exact Gaussian rationals Q(i) via Pythagorean half-angle parameters.
Checked all three Prop main1 conditions (nilpotency X1^2=0, anticommutator X0 X1 + X1 X0 = X1, trace/norm balance), rational Loring branches, and non-real complex Rieffel witnesses.
Formalized 20 constructive Lean 4.36.0 theorems proving X1 nilpotency/determinant vanishing, Pythagorean Bott scaling relations, and scaled matrix anticommutation.
