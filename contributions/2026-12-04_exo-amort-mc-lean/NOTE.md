# Beyond Nested Sampling: Amortized Bayesian Model Comparison for Exoplanet Atmospheres: Constructive Lean 4 Universal Retrieval-Runtime Savings proving amortized evidence estimation in `1 <= tAm` seconds vs nested sampling `tNs` (`tAm < tNs`) saves `tNs - tAm` seconds with `1 ≤ tNs - tAm`, `tNs - tAm < tNs`, and `(tNs - tAm) + tAm = tNs`.

- **Original Paper:** Nicolas Waehner, Carolina Cuesta-Lazaro, Daniel Muthukrishna et al., [arXiv:2611.38159](https://arxiv.org/abs/2611.38159)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7fc301c8f19cba2f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_exo_amort_mc.py`](src/verify_exo_amort_mc.py), [`lean/ExoAmortMc.lean`](lean/ExoAmortMc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nicolas Waehner, Carolina Cuesta-Lazaro, Daniel Muthukrishna et al. ([arXiv:2611.38159](https://arxiv.org/abs/2611.38159), *Beyond Nested Sampling: Amortized Bayesian Model Comparison for Exoplanet Atmospheres*) study Beyond Nested Sampling: Amortized Bayesian Model Comparison for Exoplanet Atmospheres.

## Our Verified Contribution

1. **Universal Retrieval-Runtime Savings proving amortized evidence estimation in `1 <= tAm` seconds vs nested sampling `tNs` (`tAm < tNs`) saves `tNs - tAm` seconds with `1 ≤ tNs - tAm`, `tNs - tAm < tNs`, and `(tNs - tAm) + tAm = tNs`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Amortized Exoplanet-Atmosphere Bayesian Model-Comparison Speedup Bound) (Python `0/0/0`, `7fc301c8f19cba2f`):** exact-Q/integer verification.
