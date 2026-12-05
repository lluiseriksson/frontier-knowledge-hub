# Sweep #6455 — Testing the temporal stability of the optical--radio celestial reference frame tie with Gaia DR4 and VLBI time series: Constructive Lean 4 Universal Optical-Radio Frame Tie Offset proving Gaia DR4 optical position `pOpt` and VLBI radio centroid `pRad` satisfy `min pOpt pRad + Int.natAbs ((pOpt : Int) - (pRad : Int)) = max pOpt pRad`, achieving an exact frame tie iff `pOpt = pRad`. (`arXiv:2612.04810`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Qiqi Wu, Shilong Liao, Qi Xu, Ye Ding, Keyu Zhu, Shangyu Wen, Zhaoxiang Qi ([arXiv:2612.04810](https://arxiv.org/abs/2612.04810))
- **Contribution:** `contributions/2026-12-04_gaia-vlbi-crf-lean` (#6242)
- **Verification:** Python `0/0/0` (`b0de2762afb3b1a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Optical-Radio Frame Tie Offset proving Gaia DR4 optical position `pOpt` and VLBI radio centroid `pRad` satisfy `min pOpt pRad + Int.natAbs ((pOpt : Int) - (pRad : Int)) = max pOpt pRad`, achieving an exact frame tie iff `pOpt = pRad`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Gaia DR4 vs VLBI Optical-Radio Celestial Reference Frame Offset Identity) (`0/0/0`):** exact arithmetic audit (`b0de2762afb3b1a1`).
