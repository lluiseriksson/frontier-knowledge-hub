# Sweep #15773 — 3-Query Locally Correctable Linear Code Over Any Field (`arXiv:2612.07561`, Cycle #1326)

- **Date:** 2026-12-07
- **Paper:** *A Simple 3-Query Locally Correctable Linear Code Over Arbitrary Fields*, `arXiv:2612.07561` (`cs.CC/math.CO`)
- **Contribution:** [#14751 — `contributions/2026-12-07_stade_3query_lcc_arbitrary_fields/NOTE.md`](../contributions/2026-12-07_stade_3query_lcc_arbitrary_fields/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15803` | **Lemma ID:** `LEM-2026-12-07-333316685`
- **Verification:** **CLEAN PASS** — 68/68 exact coordinate-coupling, linear recovery, and Fraction Bernoulli-bound checks pass (SHA-256 `a8c3c7e8c0c6a9cadd9109d7e4b4d0ff5c1909dc82e9f63b74be3142c55ac895`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact 3-query coupling x = y - (k-1)z + kw in {0..k-1} across all k=2..15, uniform y,z marginals, and exact degree-1 codeword reconstruction.
- Verified exact rational success bound ((5n-1)/(5n))^n - 3/60 >= 4/5 - 1/20 = 3/4 across n=1..24 (thm:correctability).
- Verified arbitrary-field dimension-n injectivity on {0..5n-1}^n beating the 2-query real characteristic-0 barrier.
