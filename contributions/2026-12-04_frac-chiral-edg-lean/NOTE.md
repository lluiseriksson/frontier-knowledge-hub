# Fractionalized chiral edge dynamics from initial product states: Constructive Lean 4 Universal Chiral-Edge Weight Split proving quenched product-state excitation weight `wTot` partitioned into ballistically propagating chiral edge mode `1 <= wEdge` and static bulk vison excitations `wBulk` (`wEdge + wBulk = wTot`) satisfies `wBulk < wTot` and `wTot - wEdge = wBulk`.

- **Original Paper:** Shi Feng, Willian M. H. Natori, Michael Knap et al., [arXiv:2611.37785](https://arxiv.org/abs/2611.37785)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bac25ded0b035ebe`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_frac_chiral_edg.py`](src/verify_frac_chiral_edg.py), [`lean/FracChiralEdg.lean`](lean/FracChiralEdg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shi Feng, Willian M. H. Natori, Michael Knap et al. ([arXiv:2611.37785](https://arxiv.org/abs/2611.37785), *Fractionalized chiral edge dynamics from initial product states*) study Fractionalized chiral edge dynamics from initial product states.

## Our Verified Contribution

1. **Universal Chiral-Edge Weight Split proving quenched product-state excitation weight `wTot` partitioned into ballistically propagating chiral edge mode `1 <= wEdge` and static bulk vison excitations `wBulk` (`wEdge + wBulk = wTot`) satisfies `wBulk < wTot` and `wTot - wEdge = wBulk`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Fractionalized Chiral-Edge vs Bulk Quasiparticle-Weight Conservation) (Python `0/0/0`, `bac25ded0b035ebe`):** exact-Q/integer verification.
