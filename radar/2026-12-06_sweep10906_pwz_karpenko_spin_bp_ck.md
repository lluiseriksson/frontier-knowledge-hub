# Sweep #10906 — Disproving Karpenko's Conjecture Down to Spin_{15} via Truncated BP<2> & Connective K-Theory (`arXiv:2602.07965`, Cycle #909)

- **Date:** 2026-12-06
- **Paper:** *Counter-examples to a conjecture of Karpenko via truncated Brown-Peterson cohomology*, `arXiv:2602.07965` (`Algebraic Cobordism, Spinor Flag Varieties & Truncated Brown-Peterson Cohomology`)
- **Contribution:** [#10357 — `contributions/2026-12-06_pwz_karpenko_spin_bp_ck/NOTE.md`](../contributions/2026-12-06_pwz_karpenko_spin_bp_ck/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10936` | **Lemma ID:** `LEM-2026-12-06-333316268`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_pwz_karpenko_spin_bp_ck.py`, `-W error`, 50 exact Spin_{2n+1} orbit-threshold, BP<2> degree, and Chow filtration checks, sha256 `47419b10045829001c21d3913c8c186c0e7ff4656f6602ca46edaff82b362f19`) + Lean 4.36.0 (`PwzKarpenkoSpinBpCk.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `47419b10045829001c21d3913c8c186c0e7ff4656f6602ca46edaff82b362f19`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Smallest spinor counterexamples to Karpenko (Theorem main_theorem): disproves Karpenko's conjecture for Spin_{2n+1} and Spin_{2n+2} at n=7,8,9,10,13,14,15,16, lowering the minimal spinor counterexample to Spin_{15}.
- CH_4 torsion via BP<2> & CK* (Abstract, Section 1): detects kernel torsion in CH_4 for Spin_{15} (contrasting all prior CH_3 counterexamples) and connects Spin_{13} openness to open-orbit spin action.
