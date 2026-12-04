# Boundary Accuracy Does Not Predict Grading Correctness: A Controlled Error-Injection Study, Metric Audit and Pre-Registered Verdict on Meibomian Gland Segmentation: Constructive Lean 4 Universal metric-discordance theorem proving whenever model A beats model B in boundary score (`bB < bA`) yet suffers higher clinical grading error (`eB < eA`), boundary superiority fails to imply lower grading error (`bB < bA` and `eB < eA` implies `1 <= bA - bB` and `1 <= eA - eB`)

- **Original Paper:** Koshun Huang, [arXiv:2612.01345](https://arxiv.org/abs/2612.01345)
- **Date (UTC):** 2026-12-04T09:45:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`24b5fc8f9ada6d12`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meibomian_metric_gap.py`](src/verify_meibomian_metric_gap.py), [`lean/MeibomianMetricGap.lean`](lean/MeibomianMetricGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Koshun Huang ([arXiv:2612.01345](https://arxiv.org/abs/2612.01345), *Boundary Accuracy Does Not Predict Grading Correctness: A Controlled Error-Injection Study, Metric Audit and Pre-Registered Verdict on Meibomian Gland Segmentation*) study Boundary Accuracy Does Not Predict Grading Correctness: A Controlled Error-Injection Study, Metric Audit and Pre-Registered Verdict on Meibomian Gland Segmentation.

## Our Verified Contribution

1. **Universal metric-discordance theorem proving whenever model A beats model B in boundary score (`bB < bA`) yet suffers higher clinical grading error (`eB < eA`), boundary superiority fails to imply lower grading error (`bB < bA` and `eB < eA` implies `1 <= bA - bB` and `1 <= eA - eB`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Meibomian-Gland Boundary-vs-Grading Metric Discordance Witness) (Python `0/0/0`, `24b5fc8f9ada6d12`):** exact-Q/integer verification.
