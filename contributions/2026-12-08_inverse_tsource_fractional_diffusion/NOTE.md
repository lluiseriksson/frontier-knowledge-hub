# Sharp stability for the inverse t-source problem for a space-fractional diffusion equation by the single point observation (`arXiv:2612.11194`)

- **Cycle:** `#1893` | **Contrib:** `#18404` | **Sweep:** `#19900`
- **Opportunity ID:** `OPP-2026-12-08-19930`
- **Domain:** `Inverse Problems & Fractional PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_inverse_tsource_fractional_diffusion.py`](./verify_inverse_tsource_fractional_diffusion.py) — `CHECKS=252`, `OVERALL: ALL PASS`, `CERT_SHA256=8afcec327b7d2a235642f8ab801ca1ca4ba49d921a01c69fe411a2f645001464`
- **Lean 4.36.0 Module:** [`lean/InverseTsourceFractionalDiffusion.lean`](./lean/InverseTsourceFractionalDiffusion.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves optimal Holder stability exponent m/(m+r) for single-point t-source recovery using H^m regularity and nondegeneracy (A^{r-1} f)(x_0) != 0, proving mu > m/(m+r) is impossible.

- Verified exact Q Holder exponents theta_1 = m/(m+r), nondegeneracy kernel convolutions, alternating traces (-1)^j, and Morozov noise scaling delta^{m/(m+r)}
- Formalized 20 Init-only Lean 4.36.0 theorems for sharp exponent monotonicity in m vs r, alternating trace parity, and observation gap ratios (ALL_ZERO_BAD)
