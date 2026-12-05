# Penetration Resistance Force in Granular Matter: Constructive Lean 4 Universal Poncelet Granular-Drag Partition proving total penetration resistance `fTot = fStat + fInert` with positive inertial drag `1 <= fInert` satisfies `fStat < fTot` and `fTot - fStat = fInert`.

- **Original Paper:** Tongge Wen, Xiaoyu Yang, Guang-Kui Xu et al., [arXiv:2611.41297](https://arxiv.org/abs/2611.41297)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca7d04f4d13be6f0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gran_pen_force.py`](src/verify_gran_pen_force.py), [`lean/GranPenForce.lean`](lean/GranPenForce.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tongge Wen, Xiaoyu Yang, Guang-Kui Xu et al. ([arXiv:2611.41297](https://arxiv.org/abs/2611.41297), *Penetration Resistance Force in Granular Matter*) study Penetration Resistance Force in Granular Matter.

## Our Verified Contribution

1. **Universal Poncelet Granular-Drag Partition proving total penetration resistance `fTot = fStat + fInert` with positive inertial drag `1 <= fInert` satisfies `fStat < fTot` and `fTot - fStat = fInert`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Granular-Matter Penetration-Resistance Quasi-Static Plus Inertial Force Sum) (Python `0/0/0`, `ca7d04f4d13be6f0`):** exact-Q/integer verification.
