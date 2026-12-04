# AirViewCars: Aerial Views for Active Fine-Grained Vehicle Recognition: Constructive Lean 4 Universal Active-View Acquisition Bound proving acquiring `vAct >= 1` informative aerial angles beyond initial view `vInit` inside flight cap `vInit + vAct <= vCap` strictly expands multi-view evidence `vInit < vInit + vAct ∧ vInit + vAct <= vCap`

- **Original Paper:** Lan Luo, Haojia Wei, Jue Chen, Ziqi Ye, Xue Jiang, Zhihang Zhong, Yue Zhou, [arXiv:2612.05439](https://arxiv.org/abs/2612.05439)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`81547e59fc577cea`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_airviewcars_fg.py`](src/verify_airviewcars_fg.py), [`lean/AirviewcarsFg.lean`](lean/AirviewcarsFg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lan Luo, Haojia Wei, Jue Chen, Ziqi Ye, Xue Jiang, Zhihang Zhong, Yue Zhou ([arXiv:2612.05439](https://arxiv.org/abs/2612.05439), *AirViewCars: Aerial Views for Active Fine-Grained Vehicle Recognition*) study AirViewCars: Aerial Views for Active Fine-Grained Vehicle Recognition.

## Our Verified Contribution

1. **Universal Active-View Acquisition Bound proving acquiring `vAct >= 1` informative aerial angles beyond initial view `vInit` inside flight cap `vInit + vAct <= vCap` strictly expands multi-view evidence `vInit < vInit + vAct ∧ vInit + vAct <= vCap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AirViewCars Active Aerial Multi-View Selection Budget Bound) (Python `0/0/0`, `81547e59fc577cea`):** exact-Q/integer verification.
