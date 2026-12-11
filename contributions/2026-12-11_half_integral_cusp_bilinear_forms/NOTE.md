# Improved bilinear forms in the Fourier coefficients of half-integral weight cusp forms (`arXiv:2612.17261`)

- **Cycle:** `#3515` | **Contrib:** `#27270` | **Sweep:** `#30421`
- **Opportunity ID:** `OPP-2026-12-11-30326`
- **Domain:** `Number Theory (math.NT)`
- **Python Verifier (`-W error`):** [`verify_half_integral_cusp_bilinear_forms.py`](./verify_half_integral_cusp_bilinear_forms.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c0844907d65e3857522bb3ca7307659ea18ea99d3a29e74a87595d228e977c32`
- **Lean 4.36.0 Module:** [`HalfIntegralCuspBilinearForms.lean`](./HalfIntegralCuspBilinearForms.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies half-integral cusp-form exponent improvement from Duke-Iwaniec 155/156 down to 31/32 (31/1248 saving, thm:primes) & von Mangoldt exponent (k+1)/2 - 1/16, prop:partial X + X^{1/2} Y^2 self-dual crossover at Y <= X^{1/4}, and quadratic-reciprocity epsilon parity (eq:QR).

- Verified 3 exact-Q analytic-number-theory suites confirming 155/156 -> 31/32 gain, self-dual Y <= X^{1/4} reduction, and odd QR sign parity
- Formalized 20 Init-only Lean 4.36.0 theorems including duke_iwaniec_improved_exponent, partial_bound_beats_trivial, and qr_odd_factor_mod_two (ALL_ZERO_BAD)
