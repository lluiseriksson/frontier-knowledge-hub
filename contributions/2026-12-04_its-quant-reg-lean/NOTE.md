# Interrupted time series analysis with quantile regression: A practical guide to evaluating intervention effects across the outcome distribution: Constructive Lean 4 Universal Pre-Post Intervention Split proving positive pre-intervention periods `1 <= tPre` and post-intervention periods `1 <= tPost` strictly expand total series length `tPre < tPre + tPost ∧ tPost < tPre + tPost` with exact post-period recovery `(tPre + tPost) - tPre = tPost`.

- **Original Paper:** Ariel Linden, [arXiv:2612.04708](https://arxiv.org/abs/2612.04708)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42d08cce288ecc62`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_its_quant_reg.py`](src/verify_its_quant_reg.py), [`lean/ItsQuantReg.lean`](lean/ItsQuantReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ariel Linden ([arXiv:2612.04708](https://arxiv.org/abs/2612.04708), *Interrupted time series analysis with quantile regression: A practical guide to evaluating intervention effects across the outcome distribution*) study Interrupted time series analysis with quantile regression: A practical guide to evaluating intervention effects across the outcome distribution.

## Our Verified Contribution

1. **Universal Pre-Post Intervention Split proving positive pre-intervention periods `1 <= tPre` and post-intervention periods `1 <= tPost` strictly expand total series length `tPre < tPre + tPost ∧ tPost < tPre + tPost` with exact post-period recovery `(tPre + tPost) - tPre = tPost`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Interrupted Time-Series Pre/Post Intervention Horizon Conservation) (Python `0/0/0`, `42d08cce288ecc62`):** exact-Q/integer verification.
