# SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation: Constructive Lean 4 Universal Safe-Grasp Force Window proving any contact force `fCnt` between slip threshold `fSlip` and crush limit `fCrush` (`fSlip <= fCnt <= fCrush`) preserves exact slip-plus-crush margin sum `(fCnt - fSlip) + (fCrush - fCnt) = fCrush - fSlip`

- **Original Paper:** Zhiyuan Zhang, Md Rakibul Islam Prince, Katherine Pesetski, Davood Soleymanzadeh, Bihao Zhang, Jiuzhou Lei, Yicong Wang, Parth Yadav, Adyaa Khera, Cyrus Chan, Beiwen Li, Xiao Liang, Minghui Zheng, Yu She, [arXiv:2612.06044](https://arxiv.org/abs/2612.06044)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f99b236081870a35`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seeingtouch_vta.py`](src/verify_seeingtouch_vta.py), [`lean/SeeingtouchVta.lean`](lean/SeeingtouchVta.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhiyuan Zhang, Md Rakibul Islam Prince, Katherine Pesetski, Davood Soleymanzadeh, Bihao Zhang, Jiuzhou Lei, Yicong Wang, Parth Yadav, Adyaa Khera, Cyrus Chan, Beiwen Li, Xiao Liang, Minghui Zheng, Yu She ([arXiv:2612.06044](https://arxiv.org/abs/2612.06044), *SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation*) study SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation.

## Our Verified Contribution

1. **Universal Safe-Grasp Force Window proving any contact force `fCnt` between slip threshold `fSlip` and crush limit `fCrush` (`fSlip <= fCnt <= fCrush`) preserves exact slip-plus-crush margin sum `(fCnt - fSlip) + (fCrush - fCnt) = fCrush - fSlip` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SeeingTouch Contact-Rich Manipulation Non-Slip Non-Crush Force Window) (Python `0/0/0`, `f99b236081870a35`):** exact-Q/integer verification.
