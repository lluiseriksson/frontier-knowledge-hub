# Distance-based classification of samples of unequal sensitivity can recover the signal-to-noise ratio instead of the physics: Constructive Lean 4 Universal Confounder-Variance Partition proving decomposing total pairwise-distance variance `tot = snr + phys` with genuine physical variance `1 <= phys` satisfies `snr < tot` and `tot - snr = phys`.

- **Original Paper:** D. Vohl, [arXiv:2611.37873](https://arxiv.org/abs/2611.37873)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6f3d0f771335b5eb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_snr_dist_cls.py`](src/verify_snr_dist_cls.py), [`lean/SnrDistCls.lean`](lean/SnrDistCls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

D. Vohl ([arXiv:2611.37873](https://arxiv.org/abs/2611.37873), *Distance-based classification of samples of unequal sensitivity can recover the signal-to-noise ratio instead of the physics*) study Distance-based classification of samples of unequal sensitivity can recover the signal-to-noise ratio instead of the physics.

## Our Verified Contribution

1. **Universal Confounder-Variance Partition proving decomposing total pairwise-distance variance `tot = snr + phys` with genuine physical variance `1 <= phys` satisfies `snr < tot` and `tot - snr = phys`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Unequal-Sensitivity Distance-Classification SNR-vs-Physics Variance Split) (Python `0/0/0`, `6f3d0f771335b5eb`):** exact-Q/integer verification.
