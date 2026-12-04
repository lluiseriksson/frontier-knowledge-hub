# DiagRare-Bench: Separating Disease Priors from Patient Evidence in Language Models for Clinical Diagnosis: Constructive Lean 4 Universal Bayesian diagnostic flip proving whenever patient-evidence log-likelihood ratio strictly overcomes a negative rare-disease prior (`-p < e`), posterior log-odds become strictly positive (`0 < p + e`)

- **Original Paper:** Dharini Raghavan, Amritpal Singh, [arXiv:2612.01020](https://arxiv.org/abs/2612.01020)
- **Date (UTC):** 2026-12-04T12:05:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d8fd75a16474a50`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diagrare_prior_evid.py`](src/verify_diagrare_prior_evid.py), [`lean/DiagrarePriorEvid.lean`](lean/DiagrarePriorEvid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dharini Raghavan, Amritpal Singh ([arXiv:2612.01020](https://arxiv.org/abs/2612.01020), *DiagRare-Bench: Separating Disease Priors from Patient Evidence in Language Models for Clinical Diagnosis*) study DiagRare-Bench: Separating Disease Priors from Patient Evidence in Language Models for Clinical Diagnosis.

## Our Verified Contribution

1. **Universal Bayesian diagnostic flip proving whenever patient-evidence log-likelihood ratio strictly overcomes a negative rare-disease prior (`-p < e`), posterior log-odds become strictly positive (`0 < p + e`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DiagRare-Bench Rare-Disease Prior-vs-Patient-Evidence Posterior Flip) (Python `0/0/0`, `8d8fd75a16474a50`):** exact-Q/integer verification.
