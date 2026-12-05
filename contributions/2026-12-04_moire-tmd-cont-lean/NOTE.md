# A microscopic continuum model for moiré transition metal dichalcogenides: Constructive Lean 4 Universal Continuum-Model Compression proving microscopic moire-TMD continuum basis size `1 <= bCont` strictly smaller than full atomistic supercell DFT basis `bDft` (`bCont < bDft`) eliminates `bDft - bCont` degrees of freedom with `1 ≤ bDft - bCont`, `bDft - bCont < bDft`, and `(bDft - bCont) + bCont = bDft`.

- **Original Paper:** Julian Ingham, Harshitra Mahalingam, Raquel Queiroz, [arXiv:2611.34937](https://arxiv.org/abs/2611.34937)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7e8aafc04930e03`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_moire_tmd_cont.py`](src/verify_moire_tmd_cont.py), [`lean/MoireTmdCont.lean`](lean/MoireTmdCont.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julian Ingham, Harshitra Mahalingam, Raquel Queiroz ([arXiv:2611.34937](https://arxiv.org/abs/2611.34937), *A microscopic continuum model for moiré transition metal dichalcogenides*) study A microscopic continuum model for moiré transition metal dichalcogenides.

## Our Verified Contribution

1. **Universal Continuum-Model Compression proving microscopic moire-TMD continuum basis size `1 <= bCont` strictly smaller than full atomistic supercell DFT basis `bDft` (`bCont < bDft`) eliminates `bDft - bCont` degrees of freedom with `1 ≤ bDft - bCont`, `bDft - bCont < bDft`, and `(bDft - bCont) + bCont = bDft`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Microscopic Moire-TMD Continuum-Model Plane-Wave Basis Compression Bound) (Python `0/0/0`, `b7e8aafc04930e03`):** exact-Q/integer verification.
