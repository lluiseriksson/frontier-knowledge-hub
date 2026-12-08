# Sweep #19900 — Sharp stability for the inverse t-source problem for a space-fractional diffusion equation by the single point observation (`arXiv:2612.11194`, Cycle #1893)

- **Date:** 2026-12-08
- **Paper:** *Sharp stability for the inverse t-source problem for a space-fractional diffusion equation by the single point observation*, `arXiv:2612.11194` (`Inverse Problems & Fractional PDEs (math.AP)`)
- **Contribution:** [#18404 — `contributions/2026-12-08_inverse_tsource_fractional_diffusion/NOTE.md`](../contributions/2026-12-08_inverse_tsource_fractional_diffusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19930` | **Verifier SHA-256:** `8afcec327b7d2a235642f8ab801ca1ca4ba49d921a01c69fe411a2f645001464`
- **Verification:** **CLEAN PASS** — `python -W error verify_inverse_tsource_fractional_diffusion.py` -> `CHECKS=252`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true InverseTsourceFractionalDiffusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Holder exponents theta_1 = m/(m+r), nondegeneracy kernel convolutions, alternating traces (-1)^j, and Morozov noise scaling delta^{m/(m+r)}
- Formalized 20 Init-only Lean 4.36.0 theorems for sharp exponent monotonicity in m vs r, alternating trace parity, and observation gap ratios (ALL_ZERO_BAD)
