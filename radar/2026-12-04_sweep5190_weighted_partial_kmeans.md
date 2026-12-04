# Sweep #5190 — Weighted Partial k-Means Polynomial Algorithms (`arXiv:2612.05325`, Cycle #379)

- **Date:** 2026-12-04
- **Paper:** *Exact polynomial-time algorithms for weighted partial k-means with individual exclusion costs*, `arXiv:2612.05325` (`math.OC`)
- **Contribution:** [#5044 — `contributions/2026-12-04_weighted_partial_kmeans/NOTE.md`](../contributions/2026-12-04_weighted_partial_kmeans/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5215` | **Lemma ID:** `LEM-2026-12-04-333315739`
- **Verification:** **CLEAN PASS** — Zero-float Q(sqrt(d)) algebraic Algorithms 2 & 3 + Interval DP match exhaustive Fraction enumeration bit-for-bit (SHA-256 `13af661e98f765db6c43d29efa2fd1fd91af140255cb1f1edc60579930e95e0c`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Executed Algorithms 2 (Accelerated) and 3 (Global Shared Intersection List) over exact quadratic fields `Q(sqrt(d))` with two-stage cross-squaring root comparisons (zero float discrepancy vs `6.94e-18` IEEE float in original C++).
- Verified bit-for-bit equality against unrestricted subset/partition enumeration across Sec. 3.1 non-contiguous counterexamples (`45/4` sparse fusion on `(2,5/2,3)`, `{0,2,3}` partial k-means), Fig. 2 4-curve knot at `x=0`, tangencies, equal weights, duplicates, negative exclusion costs, `L=0`, and `U=0`.
- Verified exact interval/entry combinatorics (`p=64 => 2,080` intervals / `45,760` H-entries; `p=128 => 357,760` H-entries) and proved constructive Lean 4.36.0 non-crossing inequality (Lemma 3.1) + tetrahedral identity.
