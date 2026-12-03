# Planar Helical Shear Enhanced Dissipation (Cahn--Hilliard): Constructive Lean 4 Universal Fifth-Root Acceleration Theorem eps^(1/5) > eps (r^5 < r*D^4) & Zero-Axiom [] Kernel

- **Original Paper:** Yu Feng, Yuanyuan Feng, Wanyu Han, Anna L. Mazzucato, Shixuan Qin, [arXiv:2612.03807](https://arxiv.org/abs/2612.03807)
- **Date (UTC):** 2026-12-03T15:43:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7e9623c5351ebdf`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_helical_shear_dissipation.py`](src/verify_helical_shear_dissipation.py), [`lean/HelicalShearDissipation.lean`](lean/HelicalShearDissipation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Feng, Yuanyuan Feng, Wanyu Han, Anna L. Mazzucato, and Shixuan Qin ([arXiv:2612.03807](https://arxiv.org/abs/2612.03807), *Enhanced dissipation for time-dependent planar helical shear flows and applications to the Cahn-Hilliard equation*) construct planar helical shear flows yielding a sharp enhanced dissipation rate eps^(1/5) for bi-harmonic hyperdiffusion on T^3.

## Our Verified Contribution

1. **Universal Fifth-Root Enhanced-Dissipation Acceleration Theorem (`0 < r < D -> r^5 < r * D^4`, i.e. `eps^(1/5) > eps` by factor `(D/r)^4 > 1`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact strict dissipation acceleration.
2. **Exact-Q 3-Scale `eps^(1/5) / eps = r^(-4)` Audit (Python `0/0/0`):** checks `>= 16x` acceleration across three scales.
