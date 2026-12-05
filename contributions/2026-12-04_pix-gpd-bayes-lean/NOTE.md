# Bayesian reconstruction of pixelated generalized parton distributions: Constructive Lean 4 Universal Pixelated GPD Domain Split proving total reconstructed `(x, xi)` pixels `nTot` separated into valence/sea DGLAP exterior pixels `nDgl` (`|x| >= xi`) and ERBL central-region pixels `1 <= nErb` (`nDgl + nErb = nTot`) satisfies `nDgl < nTot` and `nTot - nDgl = nErb`.

- **Original Paper:** Zhite Yu, Marco Zaccheddu, W. Melnitchouk et al., [arXiv:2611.37868](https://arxiv.org/abs/2611.37868)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cfc5143ff730d543`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pix_gpd_bayes.py`](src/verify_pix_gpd_bayes.py), [`lean/PixGpdBayes.lean`](lean/PixGpdBayes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhite Yu, Marco Zaccheddu, W. Melnitchouk et al. ([arXiv:2611.37868](https://arxiv.org/abs/2611.37868), *Bayesian reconstruction of pixelated generalized parton distributions*) study Bayesian reconstruction of pixelated generalized parton distributions.

## Our Verified Contribution

1. **Universal Pixelated GPD Domain Split proving total reconstructed `(x, xi)` pixels `nTot` separated into valence/sea DGLAP exterior pixels `nDgl` (`|x| >= xi`) and ERBL central-region pixels `1 <= nErb` (`nDgl + nErb = nTot`) satisfies `nDgl < nTot` and `nTot - nDgl = nErb`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian Pixelated-GPD DGLAP-vs-ERBL Kinematic Grid Partition Identity) (Python `0/0/0`, `cfc5143ff730d543`):** exact-Q/integer verification.
