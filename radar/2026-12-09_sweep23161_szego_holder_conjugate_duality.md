# Sweep #23161 — Sharp weighted endpoints for the spherical Szego projection and related singular integrals (`arXiv:2612.10673`, Cycle #2485)

- **Date:** 2026-12-09
- **Paper:** *Sharp weighted endpoints for the spherical Szego projection and related singular integrals*, `arXiv:2612.10673` (`Harmonic Analysis & Weighted Spherical Szego Endpoints (math.FA)`)
- **Contribution:** [#20990 — `contributions/2026-12-09_szego_holder_conjugate_duality/NOTE.md`](../contributions/2026-12-09_szego_holder_conjugate_duality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22687` | **Verifier SHA-256:** `22187dee92c50f807ba25440bd7814c121c2cec0ac7bd84f5efc34772fea5e3c`
- **Verification:** **CLEAN PASS** — `python -W error verify_szego_holder_conjugate_duality.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SzegoHolderConjugateDuality.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Holder conjugate exponent, Muckenhoupt A_2 Jensen lower bound, and weak-L^1 distribution level checks
- Formalized 20 Init-only Lean 4.36.0 theorems including holder_shifted_prod, a2_cauchy_schwarz_two, and proj_complement_orthog (ALL_ZERO_BAD)
