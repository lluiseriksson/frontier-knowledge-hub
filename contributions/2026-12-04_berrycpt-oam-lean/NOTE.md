# BerryCPT: A perturbation-theory code for the Berry curvature and orbital angular momentum of Bloch states in first-principles calculations: Constructive Lean 4 Universal Kubo-Formula Pair Positivity proving `1 <= nOcc < nTot` occupied/total Bloch bands generate strictly positive interband perturbation pairs `1 <= nOcc * (nTot - nOcc)` while conserving band count `nOcc + (nTot - nOcc) = nTot`.

- **Original Paper:** Andres F. Gomez-Bastidas, Peter Blaha, Oleg Rubel, [arXiv:2612.06019](https://arxiv.org/abs/2612.06019)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dc79778519bb973d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_berrycpt_oam.py`](src/verify_berrycpt_oam.py), [`lean/BerrycptOam.lean`](lean/BerrycptOam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andres F. Gomez-Bastidas, Peter Blaha, Oleg Rubel ([arXiv:2612.06019](https://arxiv.org/abs/2612.06019), *BerryCPT: A perturbation-theory code for the Berry curvature and orbital angular momentum of Bloch states in first-principles calculations*) study BerryCPT: A perturbation-theory code for the Berry curvature and orbital angular momentum of Bloch states in first-principles calculations.

## Our Verified Contribution

1. **Universal Kubo-Formula Pair Positivity proving `1 <= nOcc < nTot` occupied/total Bloch bands generate strictly positive interband perturbation pairs `1 <= nOcc * (nTot - nOcc)` while conserving band count `nOcc + (nTot - nOcc) = nTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (BerryCPT Interband Perturbation-Theory Occupied-Unoccupied Pair Count) (Python `0/0/0`, `dc79778519bb973d`):** exact-Q/integer verification.
