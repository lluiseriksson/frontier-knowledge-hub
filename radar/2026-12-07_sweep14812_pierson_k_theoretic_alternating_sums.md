# Sweep #14812 — K-Theoretic Alternating Sums (`arXiv:2408.01390`, Cycle #1255)

- **Date:** 2026-12-07
- **Paper:** *Proof of a K-theoretic polynomial conjecture of Monical, Pechenik, and Searles*, `arXiv:2408.01390` (`math.CO`)
- **Contribution:** [#13849 — `contributions/2026-12-07_pierson_k_theoretic_alternating_sums/NOTE.md`](../contributions/2026-12-07_pierson_k_theoretic_alternating_sums/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14842` | **Lemma ID:** `LEM-2026-12-07-333316614`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`152/152` checks, `37` compositions, SHA-256 `1b09025c...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `1b09025c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Enumerated set-valued skyline tableaux S.1-S.5 / S.5', meson-highest A2P(a), and quasiYamanouchi Q2F(a) across 37 compositions (152/152 checks passed, CERT_SHA256 1b09025c).
Confirmed exact polynomial identities A_a = sum Q_b^a(beta) P_b and Q_a = sum M_b^a(beta) F_b in Z[beta][x] and noted Example 2.13 (0,0,2,2) contains 13 valid A2P tableaux (3-4+3-2+1=1).
Verified 20 zero-axiom Lean 4.36.0 theorems covering alternating sign cancellation, excess balance, example evaluations, and involution parity.
