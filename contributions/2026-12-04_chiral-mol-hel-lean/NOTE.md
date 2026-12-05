# Helicity of Stationary Chiral Molecules: Constructive Lean 4 Universal Chiral-Helicity Contrast proving when left-handed current weight `hL` strictly exceeds right-handed weight `1 <= hR` (`hR < hL`), net molecular helicity `hL - hR` satisfies `1 ≤ hL - hR`, `hL - hR < hL`, and `(hL - hR) + hR = hL`.

- **Original Paper:** Ivanina Ilieva, Christof Holzer, Lukas Rebholz et al., [arXiv:2611.38149](https://arxiv.org/abs/2611.38149)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`de5b34763f7e3979`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chiral_mol_hel.py`](src/verify_chiral_mol_hel.py), [`lean/ChiralMolHel.lean`](lean/ChiralMolHel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ivanina Ilieva, Christof Holzer, Lukas Rebholz et al. ([arXiv:2611.38149](https://arxiv.org/abs/2611.38149), *Helicity of Stationary Chiral Molecules*) study Helicity of Stationary Chiral Molecules.

## Our Verified Contribution

1. **Universal Chiral-Helicity Contrast proving when left-handed current weight `hL` strictly exceeds right-handed weight `1 <= hR` (`hR < hL`), net molecular helicity `hL - hR` satisfies `1 ≤ hL - hR`, `hL - hR < hL`, and `(hL - hR) + hR = hL`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stationary Chiral-Molecule Left-Right Helicity Imbalance Bound) (Python `0/0/0`, `de5b34763f7e3979`):** exact-Q/integer verification.
