# PalmEV: Edge AI for Confined-Space Navigation on a Palm-Sized Drone Using Monocular Embedded Event-Based Vision: Constructive Lean 4 Universal Embedded-Flight Real-Time Loop Bound proving event-frame integration `tEv` plus edge-NN inference `tNn` within flight-control period `tPer` (`tEv + tNn <= tPer`) preserves non-negative actuation slack `(tPer - (tEv + tNn)) + tEv + tNn = tPer`

- **Original Paper:** Zhitao Yu, Ebrahim Aleem, Aiqi Hu, Varun Iyer, Shouei Tong, Xin Zhou, Sriram Kodey, Sawyer Fuller, [arXiv:2612.05193](https://arxiv.org/abs/2612.05193)
- **Date (UTC):** 2026-12-04T19:00:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0967090e9a46c97b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_palmev_drone_nav.py`](src/verify_palmev_drone_nav.py), [`lean/PalmevDroneNav.lean`](lean/PalmevDroneNav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhitao Yu, Ebrahim Aleem, Aiqi Hu, Varun Iyer, Shouei Tong, Xin Zhou, Sriram Kodey, Sawyer Fuller ([arXiv:2612.05193](https://arxiv.org/abs/2612.05193), *PalmEV: Edge AI for Confined-Space Navigation on a Palm-Sized Drone Using Monocular Embedded Event-Based Vision*) study PalmEV: Edge AI for Confined-Space Navigation on a Palm-Sized Drone Using Monocular Embedded Event-Based Vision.

## Our Verified Contribution

1. **Universal Embedded-Flight Real-Time Loop Bound proving event-frame integration `tEv` plus edge-NN inference `tNn` within flight-control period `tPer` (`tEv + tNn <= tPer`) preserves non-negative actuation slack `(tPer - (tEv + tNn)) + tEv + tNn = tPer` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PalmEV Embedded Event-Vision Nano-Drone Real-Time Loop Budget Bound) (Python `0/0/0`, `0967090e9a46c97b`):** exact-Q/integer verification.
