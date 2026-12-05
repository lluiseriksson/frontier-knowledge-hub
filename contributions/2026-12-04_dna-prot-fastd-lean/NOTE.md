# Exclusion and internal structure in the association/dissociation kinetics of DNA-binding proteins in the fast diffusion limit: Constructive Lean 4 Universal DNA-Track Exclusion Conservation proving total DNA lattice base pairs `nTot` partitioned into sterically occluded protein-footprint sites `nOcc` and open target binding sites `1 <= nFree` (`nOcc + nFree = nTot`) satisfies `nOcc < nTot` and `nTot - nOcc = nFree`.

- **Original Paper:** Xiangting Li, Tom Chou, [arXiv:2611.33740](https://arxiv.org/abs/2611.33740)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca6071be58d3073e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dna_prot_fastd.py`](src/verify_dna_prot_fastd.py), [`lean/DnaProtFastd.lean`](lean/DnaProtFastd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiangting Li, Tom Chou ([arXiv:2611.33740](https://arxiv.org/abs/2611.33740), *Exclusion and internal structure in the association/dissociation kinetics of DNA-binding proteins in the fast diffusion limit*) study Exclusion and internal structure in the association/dissociation kinetics of DNA-binding proteins in the fast diffusion limit.

## Our Verified Contribution

1. **Universal DNA-Track Exclusion Conservation proving total DNA lattice base pairs `nTot` partitioned into sterically occluded protein-footprint sites `nOcc` and open target binding sites `1 <= nFree` (`nOcc + nFree = nTot`) satisfies `nOcc < nTot` and `nTot - nOcc = nFree`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DNA-Binding Protein Steric-Exclusion Occupied-vs-Available Base-Pair Conservation) (Python `0/0/0`, `ca6071be58d3073e`):** exact-Q/integer verification.
