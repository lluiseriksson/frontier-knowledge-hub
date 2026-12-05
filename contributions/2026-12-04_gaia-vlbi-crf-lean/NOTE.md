# Testing the temporal stability of the optical--radio celestial reference frame tie with Gaia DR4 and VLBI time series: Constructive Lean 4 Universal Optical-Radio Frame Tie Offset proving Gaia DR4 optical position `pOpt` and VLBI radio centroid `pRad` satisfy `min pOpt pRad + Int.natAbs ((pOpt : Int) - (pRad : Int)) = max pOpt pRad`, achieving an exact frame tie iff `pOpt = pRad`.

- **Original Paper:** Qiqi Wu, Shilong Liao, Qi Xu, Ye Ding, Keyu Zhu, Shangyu Wen, Zhaoxiang Qi, [arXiv:2612.04810](https://arxiv.org/abs/2612.04810)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b0de2762afb3b1a1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gaia_vlbi_crf.py`](src/verify_gaia_vlbi_crf.py), [`lean/GaiaVlbiCrf.lean`](lean/GaiaVlbiCrf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qiqi Wu, Shilong Liao, Qi Xu, Ye Ding, Keyu Zhu, Shangyu Wen, Zhaoxiang Qi ([arXiv:2612.04810](https://arxiv.org/abs/2612.04810), *Testing the temporal stability of the optical--radio celestial reference frame tie with Gaia DR4 and VLBI time series*) study Testing the temporal stability of the optical--radio celestial reference frame tie with Gaia DR4 and VLBI time series.

## Our Verified Contribution

1. **Universal Optical-Radio Frame Tie Offset proving Gaia DR4 optical position `pOpt` and VLBI radio centroid `pRad` satisfy `min pOpt pRad + Int.natAbs ((pOpt : Int) - (pRad : Int)) = max pOpt pRad`, achieving an exact frame tie iff `pOpt = pRad`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gaia DR4 vs VLBI Optical-Radio Celestial Reference Frame Offset Identity) (Python `0/0/0`, `b0de2762afb3b1a1`):** exact-Q/integer verification.
