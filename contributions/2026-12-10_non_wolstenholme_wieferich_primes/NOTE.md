# Infinitely Many Non-Wolstenholme and Non-Wieferich Primes (`arXiv:2612.09531`)

- **Cycle:** `#2915` | **Contrib:** `#23680` | **Sweep:** `#26261`
- **Opportunity ID:** `OPP-2026-12-10-26166`
- **Domain:** `Analytic Number Theory & Padé Approximations (math.NT)`
- **Python Verifier (`-W error`):** [`verify_wolstenholme_wieferich.py`](./verify_wolstenholme_wieferich.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=45258f3be0f072bcc0aadbac8addf3ccac92632d93bdb242ae608fd7b0fe27bf`
- **Lean 4.36.0 Module:** [`NonWolstenholmeWieferich.lean`](./NonWolstenholmeWieferich.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Q-valued Padé determinant nonvanishing for K_1(alpha,beta) (det != 0 for both Wolstenholme and Wieferich schemes), Wolstenholme congruences comb(2p,p) == 2 (mod p^3) and non-vanishing inverse cube sums (7 <= p <= 47), and alternating harmonic sums vs Wieferich quotients at p = 1093 and 3511.

- Verified 3 exact Fraction/modular arithmetic suites covering K_1Padé matrix non-singularity, Wolstenholme non-vanishing sums for 7 <= p <= 47, and exact Wieferich residues at p in {1093, 3511}
- Formalized 20 Init-only Lean 4.36.0 theorems including wolstenholme_k1_exact_det_cleared, wieferich_k1_exact_det_cleared, and wieferich_pf_cleared_numerator (ALL_ZERO_BAD)
