# Sweep #14820 — F_q-Linear MZV Relations & Operators (`arXiv:2611.23413`, Cycle #1263)

- **Date:** 2026-12-07
- **Paper:** *On the F_q-linear relations among multiple zeta values in positive characteristic*, `arXiv:2611.23413` (`math.NT`)
- **Contribution:** [#13857 — `contributions/2026-12-07_hu_fq_mzv_operator_relations/NOTE.md`](../contributions/2026-12-07_hu_fq_mzv_operator_relations/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14850` | **Lemma ID:** `LEM-2026-12-07-333316622`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`56/56` checks over F_q(theta), rank(BCP_w)==r_w, SHA-256 `b701c0f2...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `b701c0f2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact rational function identities in F_2(theta) and F_3(theta) for Si_{<d}(s)Si_{<d}(t), Si_d(s)Si_d(t), Si_d(s)Si_{<d}(t), and P(s)(d) = 0.
Constructed full F_2-linear span BCP_w for w=5..8 and verified exact F_2-ranks (1, 5, 17, 47) equal r_w = 2^(w-1) - |B_w|.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering weight/depth concatenation, operator P weight conservation 2q, Fibonacci K-basis, and q=2,3 dimension balances.
