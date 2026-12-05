# Sweep #9311 — Binomial Kahler Decompositions & Hochschild Homology of Additive Reciprocity Sheaves (`arXiv:2611.26947`, Cycle #658)

- **Date:** 2026-12-05
- **Paper:** *Tensor products of additive groups as reciprocity sheaves*, `arXiv:2611.26947` (`Algebraic Geometry & Motivic Homotopy Theory / Modulus Sheaves`)
- **Contribution:** [#8977 — `contributions/2026-12-05_additive_reciprocity_kahler_hochschild/NOTE.md`](../contributions/2026-12-05_additive_reciprocity_kahler_hochschild/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9341` | **Lemma ID:** `LEM-2026-12-05-333316017`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_additive_reciprocity_kahler_hochschild.py`, `-W error`, 162 exact binomial/Pascal/modulus checks, sha256 `d75e6652c0a244a468ac5f9966170a6662f0a2fd1b84a57aab3393072310cfa7`) + Lean 4.36.0 (`AdditiveReciprocityKahlerHochschild.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `d75e6652c0a244a468ac5f9966170a6662f0a2fd1b84a57aab3393072310cfa7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Mixed additive-multiplicative reciprocity decomposition (`thm:main`, `eq:maini`): over perfect fields of `char != 2`, tensoring `n+1` copies of `G_a^#` (`(P^1, 2 inf)`) with `m` copies of `G_m^#` (`(P^1, (0)+(inf))`) splits into `2^n` direct summands `Omega^{m+q}` weighted strictly by `binom(n, q)`.
Non-A^1 divergence from Milnor K-theory (`eq:Gmtensor`): pure multiplicative powers `(G_m^#)^{\otimes m}` recover improved Milnor `K`-sheaves `K_m^M`, whereas adding even one additive factor activates absolute Kahler differentials across degrees `m` through `m+n`.
Hochschild homology isolation (`thm:HHin`, `eq:HH-intro`): under coordinate multiplication on `G_a^#` in cube-invariant sheaves, `h_{0,Nis}(HH_n^{(m)}(G_a^#))` extracts cleanly the single top differential summand `Omega^{n+m}`.
Modulus & characteristic `!= 2` structure (`sec:prelim`, `app:diff`): sum-modulus divisors carry degree `2(r+s)` while `2`-invertibility supplies the `F`-linear presentation of absolute differentials and differential trace pairing.
