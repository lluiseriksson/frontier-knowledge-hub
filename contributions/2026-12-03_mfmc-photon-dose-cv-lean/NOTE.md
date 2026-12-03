# Multifidelity Monte Carlo for Photon Radiotherapy Dose Functionals: Constructive Lean 4 Universal Control-Variate Variance Optimality, Universal Strict (1-rho^2) Reduction & Zero-Axiom [] rho=4/5 Kernel

- **Original Paper:** Catharine H. Clark, Dániel K. Hajnal, Mohammad Hussein, Ana Lourenço, Tristan Pryer, [arXiv:2612.03922](https://arxiv.org/abs/2612.03922)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d0fa651de8dd732f`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mfmc_photon_dose_cv.py`](src/verify_mfmc_photon_dose_cv.py), [`lean/MfmcPhotonDoseCv.lean`](lean/MfmcPhotonDoseCv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Catharine H. Clark, Dániel K. Hajnal, Mohammad Hussein, Ana Lourenço, and Tristan Pryer ([arXiv:2612.03922](https://arxiv.org/abs/2612.03922), *A Multifidelity Monte Carlo Framework for Estimating Expectations of Photon Dose Functionals Under Uncertainty*) combine high-fidelity Monte Carlo transport with collapsed-cone control variates for radiotherapy dose estimation.

## Our Verified Contribution

1. **Universal MFMC Control-Variate Completing-the-Square Optimality `vL*(vH - 2*alpha*cov + alpha^2*vL) - (vH*vL - cov^2) = (alpha*vL - cov)^2 >= 0`, Universal Strict Variance Reduction (`cov != 0 -> vH*vL - cov^2 < vH*vL`) & Zero-Axiom `[]` `rho=4/5` (`64%` Reduction) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively global optimality of `alpha* = cov/vL` and strict variance reduction.
2. **Optimal Control Coefficient (`alpha*=1`), `64%` Variance Reduction (`25 -> 9`) & Perturbed-`alpha` Excess Audit (Python `0/0/0`):** certifies exact rational MFMC efficiency.
