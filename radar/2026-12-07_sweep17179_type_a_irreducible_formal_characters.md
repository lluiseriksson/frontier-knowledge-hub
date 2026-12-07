# Sweep #17179 — Type A Irreducible Formal Character Classification (`arXiv:2612.07125`, Cycle #1397)

- **Date:** 2026-12-07
- **Paper:** *Determining representations from type A irreducible formal characters*, `arXiv:2612.07125` (`math.RT/math.NT`)
- **Contribution:** [#16067 — `contributions/2026-12-07_type_a_irreducible_formal_characters/NOTE.md`](../contributions/2026-12-07_type_a_irreducible_formal_characters/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17209` | **Lemma ID:** `LEM-2026-12-07-333316756`
- **Verification:** **CLEAN PASS** — 23/23 exact formal-character weight multiset & Theorem main1 dimension checks pass (SHA-256 `f5b0da7d8a7e049861afa3bab8d6efafe1679507106ebd0d3e970681474718c5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact Laurent weight multiset equality in Theorem main1(iv)(a) between self-dual A_2 V(r,r) (dim (r+1)^3) and A_1^S x A_1^L decomposition for r=0..4.
- Verified exact G_2 and A_2^L branch dimensions at r=1 (dim 8: Std_7 + 1), r=2 (dim 27), and r=3 (dim 64).
- Verified exact hypercubic A_1 parity formal-character equivalence S^r(Std) + S^{r-1}(Std) == S^{2r}(Std) (dim 2r+1), plus 20 zero-axiom constructive Lean 4.36.0 theorems.
