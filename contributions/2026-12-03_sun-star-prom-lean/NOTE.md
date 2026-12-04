# Comparison between Sun-as-a-star and Spatially Resolved Velocities of Solar Prominence Eruptions: Constructive Lean 4 Universal disk-integration dilution bound proving spatially resolved eruption velocity `vDisk <= vPeak` satisfies exact dilution deficit `vDisk + (vPeak - vDisk) = vPeak`, vanishing IFF disk integration causes zero attenuation (`vDisk = vPeak`)

- **Original Paper:** Takato Otsu, Ayumi Asai, [arXiv:2612.01193](https://arxiv.org/abs/2612.01193)
- **Date (UTC):** 2026-12-04T07:17:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b9517ff432e730f1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sun_star_prom.py`](src/verify_sun_star_prom.py), [`lean/SunStarProm.lean`](lean/SunStarProm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takato Otsu, Ayumi Asai ([arXiv:2612.01193](https://arxiv.org/abs/2612.01193), *Comparison between Sun-as-a-star and Spatially Resolved Velocities of Solar Prominence Eruptions*) study Comparison between Sun-as-a-star and Spatially Resolved Velocities of Solar Prominence Eruptions.

## Our Verified Contribution

1. **Universal disk-integration dilution bound proving spatially resolved eruption velocity `vDisk <= vPeak` satisfies exact dilution deficit `vDisk + (vPeak - vDisk) = vPeak`, vanishing IFF disk integration causes zero attenuation (`vDisk = vPeak`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solar-Prominence Eruption Spatially-Resolved vs Sun-as-a-Star Velocity Bound) (Python `0/0/0`, `b9517ff432e730f1`):** exact-Q/integer verification.
