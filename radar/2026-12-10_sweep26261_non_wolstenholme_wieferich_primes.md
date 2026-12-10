# Sweep #26261 — Infinitely Many Non-Wolstenholme and Non-Wieferich Primes (`arXiv:2612.09531`, Cycle #2915)

- **Date:** 2026-12-10
- **Paper:** *Infinitely Many Non-Wolstenholme and Non-Wieferich Primes*, `arXiv:2612.09531` (`Analytic Number Theory & Padé Approximations (math.NT)`)
- **Contribution:** [#23680 — `contributions/2026-12-10_non_wolstenholme_wieferich_primes/NOTE.md`](../contributions/2026-12-10_non_wolstenholme_wieferich_primes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26166` | **Verifier SHA-256:** `45258f3be0f072bcc0aadbac8addf3ccac92632d93bdb242ae608fd7b0fe27bf`
- **Verification:** **CLEAN PASS** — `python -W error verify_wolstenholme_wieferich.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonWolstenholmeWieferich.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact Fraction/modular arithmetic suites covering K_1Padé matrix non-singularity, Wolstenholme non-vanishing sums for 7 <= p <= 47, and exact Wieferich residues at p in {1093, 3511}
- Formalized 20 Init-only Lean 4.36.0 theorems including wolstenholme_k1_exact_det_cleared, wieferich_k1_exact_det_cleared, and wieferich_pf_cleared_numerator (ALL_ZERO_BAD)
