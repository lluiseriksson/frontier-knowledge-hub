# Sweep #13415 — Fang (arXiv:2503.20383): Algebraic K-Theory of Truncated Polynomials over BP<n> & Failure of Lichtenbaum-Quillen (`arXiv:2503.20383`, Cycle #1193)

- **Date:** 2026-12-06
- **Paper:** *Algebraic K-theory of finite algebras over higher local fields*, `arXiv:2503.20383` (`math.KT`)
- **Contribution:** [#12527 — `contributions/2026-12-06_fang_algebraic_k_theory_bp_truncated_poly/NOTE.md`](../contributions/2026-12-06_fang_algebraic_k_theory_bp_truncated_poly/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13445` | **Lemma ID:** `LEM-2026-12-06-333316552`
- **Verification:** **CLEAN PASS** — verify_fang_algebraic_k_theory_bp_truncated_poly.py PASS 272/272 + FangBPTruncatedPolyK.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `e883be9bdc4fdba2caae3a355d00be0dc804d49b6b510d667541463a8cc5583b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified chromatic generator gradings |v_k| = 2(p^k - 1), strict degree monotonicity, odd-degree vanishing of BP<n>_*, and fp-type shift rules n -> n+1 -> n+2.
Checked cyclic-bar weight residue partitions mod e separating regular e=1 from singular nilpotent e >= 2 cases where W != 0 breaks Lichtenbaum-Quillen.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving chromatic degree parity and strict monotonicity, Lichtenbaum-Quillen test-type shifts, nilpotent dimension positivity for e >= 2, and cyclic weight partitions.
