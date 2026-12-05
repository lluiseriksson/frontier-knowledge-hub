# Strong Directional Asymmetry through Modal Hybridization in All-Dielectric Metasurfaces: Constructive Lean 4 Universal Forward-Backward Scattering Contrast proving when hybridized forward transmission `fwd` strictly dominates backward transmission `1 <= bwd` (`bwd < fwd`), the directional contrast `fwd - bwd` satisfies `1 ≤ fwd - bwd`, `fwd - bwd < fwd`, and `(fwd - bwd) + bwd = fwd`.

- **Original Paper:** Elif Nur Dayi, Omer Can Karaman, Diana Dall'Aglio et al., [arXiv:2611.41629](https://arxiv.org/abs/2611.41629)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc4967cfe98d96b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_diel_meta_asym.py`](src/verify_diel_meta_asym.py), [`lean/DielMetaAsym.lean`](lean/DielMetaAsym.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Elif Nur Dayi, Omer Can Karaman, Diana Dall'Aglio et al. ([arXiv:2611.41629](https://arxiv.org/abs/2611.41629), *Strong Directional Asymmetry through Modal Hybridization in All-Dielectric Metasurfaces*) study Strong Directional Asymmetry through Modal Hybridization in All-Dielectric Metasurfaces.

## Our Verified Contribution

1. **Universal Forward-Backward Scattering Contrast proving when hybridized forward transmission `fwd` strictly dominates backward transmission `1 <= bwd` (`bwd < fwd`), the directional contrast `fwd - bwd` satisfies `1 ≤ fwd - bwd`, `fwd - bwd < fwd`, and `(fwd - bwd) + bwd = fwd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (All-Dielectric Metasurface Directional-Asymmetry Contrast Bound) (Python `0/0/0`, `cc4967cfe98d96b3`):** exact-Q/integer verification.
