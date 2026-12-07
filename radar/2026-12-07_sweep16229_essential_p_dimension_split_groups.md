# Sweep #16229 — Essential p-Dimension of Split Simple Algebraic Groups (`arXiv:2612.07539`, Cycle #1337)

- **Date:** 2026-12-07
- **Paper:** *Essential p-dimension of split simple algebraic groups*, `arXiv:2612.07539` (`math.AG/math.RT`)
- **Contribution:** [#15182 — `contributions/2026-12-07_essential_p_dimension_split_groups/NOTE.md`](../contributions/2026-12-07_essential_p_dimension_split_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16259` | **Lemma ID:** `LEM-2026-12-07-333316696`
- **Verification:** **CLEAN PASS** — 133/133 exact valuation and dimension-gap checks pass across Type A, PGO+, PGSp, and exceptional types (SHA-256 `6fb1c77df536615b0d5d7ae2f71fc5eda5edcc4c77a1bedba673be9b4f395b0d`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Theorem thm:main(a) integrality and exact n = ed(PGO_n^+) - ed(PGSp_n) identity across q=2^a (a=1..6) and odd m=3..23, isolating the PGSp_12 = 7 exception (vs asymptotic formula 2).
- Verified complete 6-branch Type A_{n-1} formula ed_k(SL_n/mu_d; p) and coprime-factor invariance across primes p in {2,3,5,7} and r=0..4.
- Verified Theorem thm:main(b) exceptional values HSpin_12(6), E7_sc(11), E7_ad(27), HSpin_16=E8(72 at p=2), E8(22 at p=3), E6_ad(12 at p=3) with dim V - dim G representation upper bounds.
