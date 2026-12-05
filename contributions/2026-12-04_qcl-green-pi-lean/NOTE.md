# Quasiclassical Green's function in the path integral approach: Constructive Lean 4 Universal Stationary-Phase Propagator Split proving high-energy propagator weight `gTot` partitioned into classical trajectory action term `gSdl` and transverse quadratic determinant correction `1 <= gFlc` (`gSdl + gFlc = gTot`) satisfies `gSdl < gTot` and `gTot - gSdl = gFlc`.

- **Original Paper:** P.A. Krachkov, [arXiv:2611.35305](https://arxiv.org/abs/2611.35305)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b325ff3f66400e3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcl_green_pi.py`](src/verify_qcl_green_pi.py), [`lean/QclGreenPi.lean`](lean/QclGreenPi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

P.A. Krachkov ([arXiv:2611.35305](https://arxiv.org/abs/2611.35305), *Quasiclassical Green's function in the path integral approach*) study Quasiclassical Green's function in the path integral approach.

## Our Verified Contribution

1. **Universal Stationary-Phase Propagator Split proving high-energy propagator weight `gTot` partitioned into classical trajectory action term `gSdl` and transverse quadratic determinant correction `1 <= gFlc` (`gSdl + gFlc = gTot`) satisfies `gSdl < gTot` and `gTot - gSdl = gFlc`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Path-Integral Quasiclassical Green Function Saddle-Action vs Fluctuation Split) (Python `0/0/0`, `0b325ff3f66400e3`):** exact-Q/integer verification.
