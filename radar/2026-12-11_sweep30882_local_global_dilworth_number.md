# Sweep #30882 — Local-global properties of the Dilworth number (`arXiv:2612.17244`, Cycle #3531)

- **Date:** 2026-12-11
- **Paper:** *Local-global properties of the Dilworth number*, `arXiv:2612.17244` (`Commutative Algebra (math.AC)`)
- **Contribution:** [#27646 — `contributions/2026-12-11_local_global_dilworth_number/NOTE.md`](../contributions/2026-12-11_local_global_dilworth_number/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30342` | **Verifier SHA-256:** `867dcf225c7db082b0a91fe4b123c8a3a9b4a6940794e696ec3d8f8982f6425c`
- **Verification:** **CLEAN PASS** — `python -W error verify_local_global_dilworth_number.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true LocalGlobalDilworthNumber.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q commutative-algebra suites confirming local-global Dilworth gap = 1, exact sequence subadditivity, and Krull dimension <= 1 bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including nonfactorial_dedekind_projective_gap, product_ring_max_vs_sum, and local_direct_sum_scale (ALL_ZERO_BAD)
