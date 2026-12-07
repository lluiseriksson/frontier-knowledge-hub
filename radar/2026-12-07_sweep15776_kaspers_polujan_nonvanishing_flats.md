# Sweep #15776 — Nonvanishing k-Flats & Higher-Order Sum-Free Functions (`arXiv:2612.07480`, Cycle #1329)

- **Date:** 2026-12-07
- **Paper:** *Nonvanishing flats of Boolean functions and higher-order sum-freedom*, `arXiv:2612.07480` (`math.CO/cs.IT`)
- **Contribution:** [#14754 — `contributions/2026-12-07_kaspers_polujan_nonvanishing_flats/NOTE.md`](../contributions/2026-12-07_kaspers_polujan_nonvanishing_flats/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15806` | **Lemma ID:** `LEM-2026-12-07-333316688`
- **Verification:** **CLEAN PASS** — 22/22 exact Gaussian 2-binomial flat, ANF degree, finite-field, and RM codeword checks pass (SHA-256 `9ee23fb390280a187cb1392e861fbafd9844285a7fcac2a21becf128a52f1dfd`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Enumerated all 2^{n-k} C(n,k)_2 affine k-flats for n=3..5 and verified prop:algebraic_degree_subspace_sums and cor:add_smaller_degree invariance.
- Verified 2nd-order sum-freedom of APN x^3 over F_{16} (140/140 2-flats) and F_{32} (1240/1240) plus 3rd-order sum-freedom of x^7 over F_{32} (620/620 3-flats).
- Verified Theorem prop:codes_vanishing-flats bijecting weight-2^k codewords of C_{F,k} in RM(n-k, n) with vanishing k-flats.
