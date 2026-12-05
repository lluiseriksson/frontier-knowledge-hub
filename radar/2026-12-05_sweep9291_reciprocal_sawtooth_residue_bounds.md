# Sweep #9291 — Large-Prime Residue Bounds & 109/360 Constant for Reciprocal Sawtooth Sums (`arXiv:2611.40438`, Cycle #638)

- **Date:** 2026-12-05
- **Paper:** *Large-prime residue bounds for reciprocal fractional-part sums (arXiv:2611.40438)*, `arXiv:2611.40438` (`Analytic Number Theory / Fractional-Part Sums`)
- **Contribution:** [#8957 — `contributions/2026-12-05_reciprocal_sawtooth_residue_bounds/NOTE.md`](../contributions/2026-12-05_reciprocal_sawtooth_residue_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9321` | **Lemma ID:** `LEM-2026-12-05-333315997`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_reciprocal_sawtooth_residue_bounds.py) passed 727 exact large-prime residue averaging, CRT alignment, Mobius cancellation, and 109/360 constant checks (`CERT_SHA256=69bd39741d65bfbed68317c19ebd5ddca53e07918217da00c4ef727d13138045`); Lean 4.36.0 (`ReciprocalSawtoothResidueBounds.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `69bd39741d65bfbed68317c19ebd5ddca53e07918217da00c4ef727d13138045`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified factorial progression averaging identity A_N(a;b) - A_N(a;b') = sum_{p in P_N} ((b%p - b'%p)/p) C_p(a;N) and CRT alignment witnesses across N=2..6 (727 checks).
Confirmed C_p(mu;N) = -A_{floor(N/p)} across N<=59 and exact rational lower bound (1/2)(1/2 + 1/12 + 1/72 + 1/120) = 109/360.
Lean 4 ReciprocalSawtoothResidueBounds.lean verified 20 theorems cleanly (0 bad axioms, CERT_SHA256 69bd39741d65bfbed68317c19ebd5ddca53e07918217da00c4ef727d13138045).
