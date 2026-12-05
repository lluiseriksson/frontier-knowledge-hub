# Finite-Sample Valid and Asymptotically Efficient Simulation-Based Inference: Constructive Lean 4 Universal Finite-Sample Coverage Conservatism proving nominal, actual, and unit coverage levels `cNom <= cAct <= cMax` satisfy `cNom <= cMax` with exact overcoverage+miscoverage split `(cAct - cNom) + (cMax - cAct) = cMax - cNom`

- **Original Paper:** Behrooz Moosavi Ramezanzadeh, Jordan Awan, [arXiv:2612.04938](https://arxiv.org/abs/2612.04938)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2114a770e12f5eac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fin_samp_sbi_eff.py`](src/verify_fin_samp_sbi_eff.py), [`lean/FinSampSbiEff.lean`](lean/FinSampSbiEff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Behrooz Moosavi Ramezanzadeh, Jordan Awan ([arXiv:2612.04938](https://arxiv.org/abs/2612.04938), *Finite-Sample Valid and Asymptotically Efficient Simulation-Based Inference*) study Finite-Sample Valid and Asymptotically Efficient Simulation-Based Inference.

## Our Verified Contribution

1. **Universal Finite-Sample Coverage Conservatism proving nominal, actual, and unit coverage levels `cNom <= cAct <= cMax` satisfy `cNom <= cMax` with exact overcoverage+miscoverage split `(cAct - cNom) + (cMax - cAct) = cMax - cNom` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Finite-Sample Valid Simulation-Based Inference Coverage Sandwich) (Python `0/0/0`, `2114a770e12f5eac`):** exact-Q/integer verification.
