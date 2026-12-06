# Sweep #13874 — Pal-Quick (arXiv:2502.07681): Quasi-Boolean Pro-2 Groups & Real Projective Reconstruction (`arXiv:2502.07681`, Cycle #1207)

- **Date:** 2026-12-06
- **Paper:** *Quasi-boolean groups*, `arXiv:2502.07681` (`math.GR`)
- **Contribution:** [#12961 — `contributions/2026-12-06_pal_quick_quasi_boolean_pro2_groups/NOTE.md`](../contributions/2026-12-06_pal_quick_quasi_boolean_pro2_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13904` | **Lemma ID:** `LEM-2026-12-06-333316566`
- **Verification:** **CLEAN PASS** — verify_pal_quick_quasi_boolean_pro2_groups.py PASS 8716/8716 + PalQuickQuasiBooleanGroups.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `ecbb0e5bfe93b24141a8afad08e4b4ace692dc2a93f027d78fb3582194cff7b6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exhaustively verified Boolean ring idempotence, characteristic-2 cancellation, and principal ideal join p = x + y - xy across F_2^k (1 <= k <= 5).
Checked connected-sum cohomology H^1 rank additivity and Frobenius Sq^1 cup-relation linearity across F_2^r Boolean subalgebras.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Boolean join associativity/absorption, mod-2 ring distributivity, char-2 Frobenius additivity, and connected-sum H^1 additivity.
