# Pre-period independence of periodic integer continued fraction expansions of sqrt(m) (`arXiv:2612.09467`)

- **Cycle:** `#2942` | **Contrib:** `#24087` | **Sweep:** `#26733`
- **Opportunity ID:** `OPP-2026-12-10-26638`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_picf_sqrt_m.py`](./verify_picf_sqrt_m.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5d29aae9f80546fa33aeb83a29005e01ab3e7176d539367b01a601e920c01fc6`
- **Lean 4.36.0 Module:** [`PeriodicContinuedFractionsPICF.lean`](./PeriodicContinuedFractionsPICF.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies continuant 2x2 matrix conjugation E(y,x) = M(y) M(x) M(y)^{-1}, BEJ trace/off-diagonal criteria eq:PCF_conditions, and determinant/Pell norm preservation under GL(2,Z) conjugation thm:main:1.

- Verified 3 exact-Z/Q suites covering continuant matrices, sqrt(7)/sqrt(14) pre-period independence reductions M_{N,l} = M_{1,l}, and trace invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including continuant_det, conj_trace_inv_neg1, and pcf_implies_pell_norm (ALL_ZERO_BAD)
