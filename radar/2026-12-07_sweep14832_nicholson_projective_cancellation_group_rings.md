# Sweep #14832 — Projective Cancellation over ZG (`arXiv:2406.08692`, Cycle #1275)

- **Date:** 2026-12-07
- **Paper:** *The cancellation property for projective modules over integral group rings*, `arXiv:2406.08692` (`math.GR`)
- **Contribution:** [#13869 — `contributions/2026-12-07_nicholson_projective_cancellation_group_rings/NOTE.md`](../contributions/2026-12-07_nicholson_projective_cancellation_group_rings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14862` | **Lemma ID:** `LEM-2026-12-07-333316634`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`26/26` zero-float F_P class-algebra & Frobenius-Schur m_H(G) checks, SHA-256 `697fbe98...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `697fbe98`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Explicitly realized Q_8..Q_{24}, ~T=SL(2, F_3), ~O subset SL(2, F_7), and direct products via permutation tables and zero-float Frobenius-Schur indicator nu_2 = -1 character checks.
Confirmed m_H values (1, 1, 2, 2, 3, 1, 2) for (Q_8, Q_{12}, Q_{16}, Q_{20}, Q_{24}, ~T, ~O) and demonstrated relative Eichler invariance under x C_3 vs non-Eichler doubling under x C_2.
Formalized 20 zero-axiom Lean 4.36.0 theorems for Eichler reflexivity/transitivity, Swan Q_{24} order threshold, BPG Wedderburn sums, and double-cover multiplicity separation.
