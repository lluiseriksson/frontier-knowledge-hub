# Energy-Efficient RIS-Assisted User-Centric Cell-Free Massive MIMO: A Game-Theoretic Framework: Constructive Lean 4 Universal User-Centric Power Reduction proving serving a UE with a compact user-centric AP cluster `nUC < nAP` at positive per-AP power `1 <= pAP` strictly cuts radio-head power `nUC * pAP < nAP * pAP` by exact saved power `(nAP - nUC) * pAP`.

- **Original Paper:** Mohammad Ezaz, Azadeh Vosoughi, [arXiv:2612.05021](https://arxiv.org/abs/2612.05021)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`95fd07928d1758ab`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ris_cf_mimo_ee.py`](src/verify_ris_cf_mimo_ee.py), [`lean/RisCfMimoEe.lean`](lean/RisCfMimoEe.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohammad Ezaz, Azadeh Vosoughi ([arXiv:2612.05021](https://arxiv.org/abs/2612.05021), *Energy-Efficient RIS-Assisted User-Centric Cell-Free Massive MIMO: A Game-Theoretic Framework*) study Energy-Efficient RIS-Assisted User-Centric Cell-Free Massive MIMO: A Game-Theoretic Framework.

## Our Verified Contribution

1. **Universal User-Centric Power Reduction proving serving a UE with a compact user-centric AP cluster `nUC < nAP` at positive per-AP power `1 <= pAP` strictly cuts radio-head power `nUC * pAP < nAP * pAP` by exact saved power `(nAP - nUC) * pAP`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (User-Centric RIS-Assisted Cell-Free Massive MIMO Active-AP Power Savings) (Python `0/0/0`, `95fd07928d1758ab`):** exact-Q/integer verification.
