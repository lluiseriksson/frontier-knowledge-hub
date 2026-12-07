# Sweep #14824 — Least Carmichael Numbers S_k (`arXiv:2611.21013`, Cycle #1267)

- **Date:** 2026-12-07
- **Paper:** *The least Carmichael numbers with k prime factors*, `arXiv:2611.21013` (`math.NT`)
- **Contribution:** [#13861 — `contributions/2026-12-07_webster_least_carmichael_k/NOTE.md`](../contributions/2026-12-07_webster_least_carmichael_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-14854` | **Lemma ID:** `LEM-2026-12-07-333316626`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`22/22` Algorithm W vs N exact tree & Korselt checks up to S_9, SHA-256 `dafe29ca...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `dafe29ca`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Demonstrated exact agreement between Algorithm W and naive tree N on T(5000, 3) and T(100000, 4) while recovering exact S_5 = 825265 and S_6 = 321197185.
Checked Lemma 3.1 node bounds P*p_max^(k-j) <= B and P^k <= B^j at every visited search node plus Korselt & cyclic criteria for S_3..S_9.
Formalized 20 zero-axiom Lean 4.36.0 theorems proving early_cutoff_unique, korselt_cofactor_mod, tree depth-1 power bounds, and concrete S_3..S_7 divisibility checks.
