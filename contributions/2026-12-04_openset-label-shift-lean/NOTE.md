# A Bayesian Approach to Reference Open-set Label Shift Estimation with Dynamic Adaptation: Constructive Lean 4 Universal open-set simplex conservation proving whenever novel-class probability mass `mNov <= M` increases by `d` at the expense of known classes, known-plus-novel mass remains exactly `M` (`(M - mNov) + mNov = M`)

- **Original Paper:** Jiawei Hu, Danilo P. Mandic, Javier A. Barria, [arXiv:2612.01484](https://arxiv.org/abs/2612.01484)
- **Date (UTC):** 2026-12-04T09:45:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3d9c06767e325d31`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_openset_label_shift.py`](src/verify_openset_label_shift.py), [`lean/OpensetLabelShift.lean`](lean/OpensetLabelShift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiawei Hu, Danilo P. Mandic, Javier A. Barria ([arXiv:2612.01484](https://arxiv.org/abs/2612.01484), *A Bayesian Approach to Reference Open-set Label Shift Estimation with Dynamic Adaptation*) study A Bayesian Approach to Reference Open-set Label Shift Estimation with Dynamic Adaptation.

## Our Verified Contribution

1. **Universal open-set simplex conservation proving whenever novel-class probability mass `mNov <= M` increases by `d` at the expense of known classes, known-plus-novel mass remains exactly `M` (`(M - mNov) + mNov = M`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian Open-Set Label-Shift Known-vs-Novel Mass Conservation) (Python `0/0/0`, `3d9c06767e325d31`):** exact-Q/integer verification.
