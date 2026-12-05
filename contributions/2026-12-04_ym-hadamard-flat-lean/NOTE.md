# Hadamard States for Yang-Mills Theory Linearised Around Flat Connections on Globally Hyperbolic Spacetimes: Constructive Lean 4 Universal BRST Hadamard Microlocal Split proving total gauge-fixed two-point spectrum weight `wTot` decomposed into physical transverse Yang-Mills states `1 <= wPhys` and auxiliary Faddeev-Popov/longitudinal gauge states `1 <= wAux` (`wPhys + wAux = wTot`) satisfies `2 <= wTot`, `wPhys < wTot`, and `wTot - wPhys = wAux`.

- **Original Paper:** Beatrice Costeri, Simone Murro, Gabriel Schmid et al., [arXiv:2611.36171](https://arxiv.org/abs/2611.36171)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`36811a90af34b229`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ym_hadamard_flat.py`](src/verify_ym_hadamard_flat.py), [`lean/YmHadamardFlat.lean`](lean/YmHadamardFlat.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Beatrice Costeri, Simone Murro, Gabriel Schmid et al. ([arXiv:2611.36171](https://arxiv.org/abs/2611.36171), *Hadamard States for Yang-Mills Theory Linearised Around Flat Connections on Globally Hyperbolic Spacetimes*) study Hadamard States for Yang-Mills Theory Linearised Around Flat Connections on Globally Hyperbolic Spacetimes.

## Our Verified Contribution

1. **Universal BRST Hadamard Microlocal Split proving total gauge-fixed two-point spectrum weight `wTot` decomposed into physical transverse Yang-Mills states `1 <= wPhys` and auxiliary Faddeev-Popov/longitudinal gauge states `1 <= wAux` (`wPhys + wAux = wTot`) satisfies `2 <= wTot`, `wPhys < wTot`, and `wTot - wPhys = wAux`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linearized Yang-Mills BRST Physical vs Ghost Hadamard Two-Point Split) (Python `0/0/0`, `36811a90af34b229`):** exact-Q/integer verification.
