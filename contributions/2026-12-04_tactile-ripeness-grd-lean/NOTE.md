# Touch Before You Harvest: A Simulator for Tactile Ripeness Grading in Robotic Tomato Harvesting: Constructive Lean 4 Universal tactile ripeness partition proving strict stiffness separation (`fOver < fRipe` and `fRipe < fUnripe`) guarantees total firmness range decomposes additively (`fUnripe - fOver = (fUnripe - fRipe) + (fRipe - fOver)`)

- **Original Paper:** Rajmeet Singh, Manveen Kaur, Appaso Gadade, Shahpour Alirezaee, [arXiv:2612.01556](https://arxiv.org/abs/2612.01556)
- **Date (UTC):** 2026-12-04T09:45:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03da9c4a0da2494a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tactile_ripeness_grd.py`](src/verify_tactile_ripeness_grd.py), [`lean/TactileRipenessGrd.lean`](lean/TactileRipenessGrd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rajmeet Singh, Manveen Kaur, Appaso Gadade, Shahpour Alirezaee ([arXiv:2612.01556](https://arxiv.org/abs/2612.01556), *Touch Before You Harvest: A Simulator for Tactile Ripeness Grading in Robotic Tomato Harvesting*) study Touch Before You Harvest: A Simulator for Tactile Ripeness Grading in Robotic Tomato Harvesting.

## Our Verified Contribution

1. **Universal tactile ripeness partition proving strict stiffness separation (`fOver < fRipe` and `fRipe < fUnripe`) guarantees total firmness range decomposes additively (`fUnripe - fOver = (fUnripe - fRipe) + (fRipe - fOver)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Robotic Tactile Tomato Ripeness Stiffness-Threshold Ordering) (Python `0/0/0`, `03da9c4a0da2494a`):** exact-Q/integer verification.
