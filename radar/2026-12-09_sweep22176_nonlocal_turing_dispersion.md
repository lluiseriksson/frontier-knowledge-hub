# Sweep #22176 — Pattern formation driven by non-local intra- and interspecific competition in two-population systems (`arXiv:2612.10854`, Cycle #2389)

- **Date:** 2026-12-09
- **Paper:** *Pattern formation driven by non-local intra- and interspecific competition in two-population systems*, `arXiv:2612.10854` (`Non-Local Intra/Interspecific Competition Turing Patterns (nlin.PS, math.AP, nlin.AO)`)
- **Contribution:** [#20125 — `contributions/2026-12-09_nonlocal_turing_dispersion/NOTE.md`](../contributions/2026-12-09_nonlocal_turing_dispersion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22206` | **Verifier SHA-256:** `4494d7b0842c69ee2ae415712aea05c56ed209eda437e0227a5062d2338538fc`
- **Verification:** **CLEAN PASS** — `python -W error verify_nonlocal_turing_dispersion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NonlocalTuringDispersion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dispersion D_max instability threshold, homogeneous balance g = s*c, and negative kernel mode necessity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dispRate_le_turing_cap, dispRate_nonpos_when_stable, and turingNumer_need_neg_phi (ALL_ZERO_BAD)
