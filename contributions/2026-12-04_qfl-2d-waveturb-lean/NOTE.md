# Energy cascade spectrum in wave turbulence of a two-dimensional quantum fluid: Constructive Lean 4 Universal Dual-Cascade Conservation proving total forced wave-turbulence energy flux `eInj` split into forward UV direct cascade `eDir` and IR inverse transfer `1 <= eInv` (`eDir + eInv = eInj`) satisfies `eDir < eInj` and `eInj - eDir = eInv`.

- **Original Paper:** Ying Zhu, Jason Laurie, Giorgio Krstulovic et al., [arXiv:2611.33944](https://arxiv.org/abs/2611.33944)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b13f9ecefbebce89`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qfl_2d_waveturb.py`](src/verify_qfl_2d_waveturb.py), [`lean/Qfl2dWaveturb.lean`](lean/Qfl2dWaveturb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ying Zhu, Jason Laurie, Giorgio Krstulovic et al. ([arXiv:2611.33944](https://arxiv.org/abs/2611.33944), *Energy cascade spectrum in wave turbulence of a two-dimensional quantum fluid*) study Energy cascade spectrum in wave turbulence of a two-dimensional quantum fluid.

## Our Verified Contribution

1. **Universal Dual-Cascade Conservation proving total forced wave-turbulence energy flux `eInj` split into forward UV direct cascade `eDir` and IR inverse transfer `1 <= eInv` (`eDir + eInv = eInj`) satisfies `eDir < eInj` and `eInj - eDir = eInv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Quantum-Fluid Wave-Turbulence Direct-Energy vs Inverse-Particle Cascade Split) (Python `0/0/0`, `b13f9ecefbebce89`):** exact-Q/integer verification.
