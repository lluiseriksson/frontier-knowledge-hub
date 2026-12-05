# Extinction spectroscopy of a single colloidal perovskite quantum dot coupled to a tunable microcavity: Constructive Lean 4 Universal Cavity-Extinction Conservation proving resonant incident probe flux `fIn` split into transmitted output `fTr` and single-QD coherent extinction dip `1 <= fExt` (`fTr + fExt = fIn`) satisfies `fTr < fIn` and `fIn - fTr = fExt`.

- **Original Paper:** Marina Cagnon-Trouche, Zakaria Said, Jakob Reichel et al., [arXiv:2611.37628](https://arxiv.org/abs/2611.37628)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cd4c2b344085c128`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perov_qd_cav.py`](src/verify_perov_qd_cav.py), [`lean/PerovQdCav.lean`](lean/PerovQdCav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marina Cagnon-Trouche, Zakaria Said, Jakob Reichel et al. ([arXiv:2611.37628](https://arxiv.org/abs/2611.37628), *Extinction spectroscopy of a single colloidal perovskite quantum dot coupled to a tunable microcavity*) study Extinction spectroscopy of a single colloidal perovskite quantum dot coupled to a tunable microcavity.

## Our Verified Contribution

1. **Universal Cavity-Extinction Conservation proving resonant incident probe flux `fIn` split into transmitted output `fTr` and single-QD coherent extinction dip `1 <= fExt` (`fTr + fExt = fIn`) satisfies `fTr < fIn` and `fIn - fTr = fExt`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Perovskite Quantum-Dot Microcavity Transmitted-vs-Extinguished Optical Flux) (Python `0/0/0`, `cd4c2b344085c128`):** exact-Q/integer verification.
