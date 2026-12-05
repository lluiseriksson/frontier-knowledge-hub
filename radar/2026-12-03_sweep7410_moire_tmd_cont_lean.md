# Sweep #7410 — A microscopic continuum model for moiré transition metal dichalcogenides: Constructive Lean 4 Universal Continuum-Model Compression proving microscopic moire-TMD continuum basis size `1 <= bCont` strictly smaller than full atomistic supercell DFT basis `bDft` (`bCont < bDft`) eliminates `bDft - bCont` degrees of freedom with `1 ≤ bDft - bCont`, `bDft - bCont < bDft`, and `(bDft - bCont) + bCont = bDft`. (`arXiv:2611.34937`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Julian Ingham, Harshitra Mahalingam, Raquel Queiroz ([arXiv:2611.34937](https://arxiv.org/abs/2611.34937))
- **Contribution:** `contributions/2026-12-04_moire-tmd-cont-lean` (#7148)
- **Verification:** Python `0/0/0` (`b7e8aafc04930e03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Continuum-Model Compression proving microscopic moire-TMD continuum basis size `1 <= bCont` strictly smaller than full atomistic supercell DFT basis `bDft` (`bCont < bDft`) eliminates `bDft - bCont` degrees of freedom with `1 ≤ bDft - bCont`, `bDft - bCont < bDft`, and `(bDft - bCont) + bCont = bDft`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Microscopic Moire-TMD Continuum-Model Plane-Wave Basis Compression Bound) (`0/0/0`):** exact arithmetic audit (`b7e8aafc04930e03`).
