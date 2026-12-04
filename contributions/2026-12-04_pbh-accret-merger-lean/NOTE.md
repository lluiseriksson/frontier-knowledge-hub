# A Semi-Analytical Method for Estimating the Impact of Post-Recombination Accretion on the Merger Rate of Primordial Black Hole Binaries Dynamically Formed in Virialized Dark Matter Halos: Constructive Lean 4 Universal binary-accretion mass identity proving componentwise mass accretion `(m1 + dm1) + (m2 + dm2) = (m1 + m2) + (dm1 + dm2)` strictly increases total binary mass whenever `1 <= dm1 + dm2`

- **Original Paper:** A. Konovalov, [arXiv:2612.00546](https://arxiv.org/abs/2612.00546)
- **Date (UTC):** 2026-12-04T07:17:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bfb8faf44f5b4329`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pbh_accret_merger.py`](src/verify_pbh_accret_merger.py), [`lean/PbhAccretMerger.lean`](lean/PbhAccretMerger.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Konovalov ([arXiv:2612.00546](https://arxiv.org/abs/2612.00546), *A Semi-Analytical Method for Estimating the Impact of Post-Recombination Accretion on the Merger Rate of Primordial Black Hole Binaries Dynamically Formed in Virialized Dark Matter Halos*) study A Semi-Analytical Method for Estimating the Impact of Post-Recombination Accretion on the Merger Rate of Primordial Black Hole Binaries Dynamically Formed in Virialized Dark Matter Halos.

## Our Verified Contribution

1. **Universal binary-accretion mass identity proving componentwise mass accretion `(m1 + dm1) + (m2 + dm2) = (m1 + m2) + (dm1 + dm2)` strictly increases total binary mass whenever `1 <= dm1 + dm2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Post-Recombination PBH Binary Accretion Total-Mass Growth Law) (Python `0/0/0`, `bfb8faf44f5b4329`):** exact-Q/integer verification.
