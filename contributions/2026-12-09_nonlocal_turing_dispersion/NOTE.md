# Pattern formation driven by non-local intra- and interspecific competition in two-population systems (`arXiv:2612.10854`)

- **Cycle:** `#2389` | **Contrib:** `#20125` | **Sweep:** `#22176`
- **Opportunity ID:** `OPP-2026-12-09-22206`
- **Domain:** `Non-Local Intra/Interspecific Competition Turing Patterns (nlin.PS, math.AP, nlin.AO)`
- **Python Verifier (`-W error`):** [`verify_nonlocal_turing_dispersion.py`](./verify_nonlocal_turing_dispersion.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4494d7b0842c69ee2ae415712aea05c56ed209eda437e0227a5062d2338538fc`
- **Lean 4.36.0 Module:** [`lean/NonlocalTuringDispersion.lean`](./lean/NonlocalTuringDispersion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies non-local competition dispersion threshold D > D_max spectral stability and negative Fourier kernel Turing instability necessity.

- Verified 3 exact-Q dispersion D_max instability threshold, homogeneous balance g = s*c, and negative kernel mode necessity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including dispRate_le_turing_cap, dispRate_nonpos_when_stable, and turingNumer_need_neg_phi (ALL_ZERO_BAD)
