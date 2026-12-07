# Sweep #17204 — Identifying Codes in GQs (`arXiv:2612.06483`, Cycle #1422)

- **Date:** 2026-12-07
- **Paper:** *New results on identifying codes in generalized quadrangles*, `arXiv:2612.06483` (`math.CO`)
- **Contribution:** [#16092 — `contributions/2026-12-07_identifying_codes_quadrangles/NOTE.md`](../contributions/2026-12-07_identifying_codes_quadrangles/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17234` | **Lemma ID:** `LEM-2026-12-07-333316781`
- **Verification:** **CLEAN PASS** — verify_identifying_codes_quadrangles.py verified parametric m=1..6 double-counting bounds on C_6, m=3 equivalence to Gravier, and GQ(2,2) bound c >= 5 (SHA-256 `635823faf1fc4767a6285e064f6b2074c9bc90b82651d966a58001da1d1a42c4`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized binomial correction terms `binomCorrection c 3 = 2*c + comb c 2` and exact equivalence `gravier_m3_equiv` + `gravier_rhs_expand` in zero-axiom Lean 4.36.0.
- Verified generalized quadrangle size/degree bounds (`GQ(2,2) -> 15, c >= 5`; `GQ(3,3) -> 40, c >= 7`).
- Verified twin-free identifying code `C = {0, 1, 2, 4}` on `C_6` satisfies `GeneralLowerBoundIdCodes` across `m = 1..6` with zero floats.
