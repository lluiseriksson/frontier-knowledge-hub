# Sweep #5635 — SeeingTouch: Grounding Touch in Vision for Contact-Rich Manipulation: Constructive Lean 4 Universal Safe-Grasp Force Window proving any contact force `fCnt` between slip threshold `fSlip` and crush limit `fCrush` (`fSlip <= fCnt <= fCrush`) preserves exact slip-plus-crush margin sum `(fCnt - fSlip) + (fCrush - fCnt) = fCrush - fSlip` (`arXiv:2612.06044`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zhiyuan Zhang, Md Rakibul Islam Prince, Katherine Pesetski, Davood Soleymanzadeh, Bihao Zhang, Jiuzhou Lei, Yicong Wang, Parth Yadav, Adyaa Khera, Cyrus Chan, Beiwen Li, Xiao Liang, Minghui Zheng, Yu She ([arXiv:2612.06044](https://arxiv.org/abs/2612.06044))
- **Contribution:** `contributions/2026-12-04_seeingtouch-vta-lean` (#5471)
- **Verification:** Python `0/0/0` (`f99b236081870a35`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Safe-Grasp Force Window proving any contact force `fCnt` between slip threshold `fSlip` and crush limit `fCrush` (`fSlip <= fCnt <= fCrush`) preserves exact slip-plus-crush margin sum `(fCnt - fSlip) + (fCrush - fCnt) = fCrush - fSlip` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SeeingTouch Contact-Rich Manipulation Non-Slip Non-Crush Force Window) (`0/0/0`):** exact arithmetic audit (`f99b236081870a35`).
