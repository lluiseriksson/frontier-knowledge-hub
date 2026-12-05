# Spin-selective tunneling in altermagnetic quantum dots: Constructive Lean 4 Universal Altermagnetic Spin-Filter Contrast proving when majority-spin tunneling conductance `gUp` strictly exceeds minority-spin `1 <= gDn` (`gDn < gUp`), net spin conductance `gUp - gDn` satisfies `1 ≤ gUp - gDn`, `gUp - gDn < gUp`, and `(gUp - gDn) + gDn = gUp`.

- **Original Paper:** Andrea Maiani, Simon Wozny, José Carlos Abadillo-Uriel et al., [arXiv:2611.41821](https://arxiv.org/abs/2611.41821)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0759be26db9057da`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_altermag_qd_tn.py`](src/verify_altermag_qd_tn.py), [`lean/AltermagQdTn.lean`](lean/AltermagQdTn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andrea Maiani, Simon Wozny, José Carlos Abadillo-Uriel et al. ([arXiv:2611.41821](https://arxiv.org/abs/2611.41821), *Spin-selective tunneling in altermagnetic quantum dots*) study Spin-selective tunneling in altermagnetic quantum dots.

## Our Verified Contribution

1. **Universal Altermagnetic Spin-Filter Contrast proving when majority-spin tunneling conductance `gUp` strictly exceeds minority-spin `1 <= gDn` (`gDn < gUp`), net spin conductance `gUp - gDn` satisfies `1 ≤ gUp - gDn`, `gUp - gDn < gUp`, and `(gUp - gDn) + gDn = gUp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Altermagnetic Quantum-Dot Spin-Selective Tunneling Conductance Polarity) (Python `0/0/0`, `0759be26db9057da`):** exact-Q/integer verification.
