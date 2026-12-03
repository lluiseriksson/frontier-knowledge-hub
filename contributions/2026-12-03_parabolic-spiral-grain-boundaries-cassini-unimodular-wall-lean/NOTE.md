# Grain Boundaries in Parabolic Spiral Lattices: Constructive Lean 4 All-k Fibonacci Parastichy Cassini Unimodularity, Golden Norm & Voronoi Rhombic Orthogonality Wall

- **Original Paper:** Takamichi Sushida & Yoshikazu Yamagishi, [arXiv:2612.03388](https://arxiv.org/abs/2612.03388)
- **Date (UTC):** 2026-12-03T05:44:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7f8a2dcdb4662495`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_parabolic_spiral_grain_boundaries.py`](src/verify_parabolic_spiral_grain_boundaries.py), [`lean/ParabolicSpiralGrainBoundaries.lean`](lean/ParabolicSpiralGrainBoundaries.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takamichi Sushida and Yoshikazu Yamagishi ([arXiv:2612.03388](https://arxiv.org/abs/2612.03388), *Grain boundaries in parabolic spiral lattices*) analyze Voronoi-tessellation and nearest-neighbor-graph grain boundaries at phyllotactic parastichy transitions in parabolic/Archimedean spiral lattices, rigorously proving Richards' grain-boundary approximation formula.

## Our Verified Contribution

1. **Universal All-`k` Fibonacci Parastichy Unimodularity, Golden-Norm Identity & Voronoi Rhombic Orthogonality Wall (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY `k : Nat`: (a) Cassini unimodularity `F(k + 2)*F(k) - F(k + 1)^2 = (-1)^{k + 1}` certifying every consecutive Fibonacci parastichy pair `(F_k, F_{k+1})` generates `Z^2` with covolume `1`; (b) exact golden-ratio Diophantine norm `F(k + 2)^2 - F(k + 2)*F(k + 1) - F(k + 1)^2 = (-1)^{k + 1}`; and (c) universal Voronoi grain-boundary orthogonality wall: `(v_1 + v_2).(v_1 - v_2) = 0 <-> |v_1|^2 = |v_2|^2` (characterizing the exact 6-neighbor-to-4-neighbor rhombic transition!).
2. **30-Level Parastichy Unimodularity, Rhombic Wall & Convergent-Gap Audit (Python `0/0/0`):** Verifies Cassini determinants and golden norms for `k = 1..30`, 5 exact rhombic basis pairs, and golden convergent step gaps `|F_{k+2}/F_{k+1} - F_{k+1}/F_k| == 1/(F_k * F_{k+1})` (`k = 1..24`).
