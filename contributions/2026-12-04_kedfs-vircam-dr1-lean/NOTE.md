# KEDFS: VISTA/VIRCAM $K_s$-band imaging of the Euclid Deep Field South -- Data Release 1: Constructive Lean 4 Universal imaging-depth integration law proving stacking one additional frame of positive exposure `1 <= tFrame` strictly increases total coadd exposure (`n * tFrame < (n + 1) * tFrame`)

- **Original Paper:** Maurilio Pannella, Mario Nonino, Alexandro Saro, Veronica Strazzullo, Piero Rosati, Paolo Tozzi, [arXiv:2612.00329](https://arxiv.org/abs/2612.00329)
- **Date (UTC):** 2026-12-04T07:17:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f7291d20273ab173`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kedfs_vircam_dr1.py`](src/verify_kedfs_vircam_dr1.py), [`lean/KedfsVircamDr1.lean`](lean/KedfsVircamDr1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maurilio Pannella, Mario Nonino, Alexandro Saro, Veronica Strazzullo, Piero Rosati, Paolo Tozzi ([arXiv:2612.00329](https://arxiv.org/abs/2612.00329), *KEDFS: VISTA/VIRCAM $K_s$-band imaging of the Euclid Deep Field South -- Data Release 1*) study KEDFS: VISTA/VIRCAM $K_s$-band imaging of the Euclid Deep Field South -- Data Release 1.

## Our Verified Contribution

1. **Universal imaging-depth integration law proving stacking one additional frame of positive exposure `1 <= tFrame` strictly increases total coadd exposure (`n * tFrame < (n + 1) * tFrame`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (KEDFS VISTA/VIRCAM Coadd Exposure-Integration Strict Monotonicity) (Python `0/0/0`, `f7291d20273ab173`):** exact-Q/integer verification.
