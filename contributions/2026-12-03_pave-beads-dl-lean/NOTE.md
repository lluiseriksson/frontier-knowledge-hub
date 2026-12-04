# Deep Learning-Based Quantification of Visible Glass Beads in Pavement Markings: Constructive Lean 4 Universal coverage-specification bound proving whenever measured visible glass-bead density `bMeas < bSpec` falls short of retroreflectivity specification, a positive deficiency `1 <= bSpec - bMeas` is detected (`bMeas + (bSpec - bMeas) = bSpec`)

- **Original Paper:** Muhammad Fahad Ali, Babak Asadi, Ramez Hajj, [arXiv:2612.02694](https://arxiv.org/abs/2612.02694)
- **Date (UTC):** 2026-12-04T04:51:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0e96ca4f35fe3162`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pave_beads_dl.py`](src/verify_pave_beads_dl.py), [`lean/PaveBeadsDl.lean`](lean/PaveBeadsDl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muhammad Fahad Ali, Babak Asadi, Ramez Hajj ([arXiv:2612.02694](https://arxiv.org/abs/2612.02694), *Deep Learning-Based Quantification of Visible Glass Beads in Pavement Markings*) study Deep Learning-Based Quantification of Visible Glass Beads in Pavement Markings.

## Our Verified Contribution

1. **Universal coverage-specification bound proving whenever measured visible glass-bead density `bMeas < bSpec` falls short of retroreflectivity specification, a positive deficiency `1 <= bSpec - bMeas` is detected (`bMeas + (bSpec - bMeas) = bSpec`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Pavement Glass-Bead Retroreflectivity Application-Deficit Conservation) (Python `0/0/0`, `0e96ca4f35fe3162`):** exact-Q/integer verification.
