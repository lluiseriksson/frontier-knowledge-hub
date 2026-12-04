# SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos: Constructive Lean 4 Universal Loop-Closure Zero-Drift Characterization proving three sequential camera displacements `d1, d2, d3 : Int` form a globally consistent closed loop (`d1 + d2 + d3 = 0`) if and only if the closing edge satisfies `d3 = -(d1 + d2)`

- **Original Paper:** Yuzheng Liu, Siyan Dong, Jincheng Han, Yi Ma, Yanchao Yang, Baoquan Chen, [arXiv:2612.05911](https://arxiv.org/abs/2612.05911)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb87f390ab30236a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_slam3r_v2_mono.py`](src/verify_slam3r_v2_mono.py), [`lean/Slam3rV2Mono.lean`](lean/Slam3rV2Mono.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuzheng Liu, Siyan Dong, Jincheng Han, Yi Ma, Yanchao Yang, Baoquan Chen ([arXiv:2612.05911](https://arxiv.org/abs/2612.05911), *SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos*) study SLAM3R-V2: Globally Consistent Dense SLAM from Monocular RGB Videos.

## Our Verified Contribution

1. **Universal Loop-Closure Zero-Drift Characterization proving three sequential camera displacements `d1, d2, d3 : Int` form a globally consistent closed loop (`d1 + d2 + d3 = 0`) if and only if the closing edge satisfies `d3 = -(d1 + d2)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SLAM3R-V2 Monocular Global Loop-Closure Displacement Conservation) (Python `0/0/0`, `fb87f390ab30236a`):** exact-Q/integer verification.
