# Thermal phases distinguished by information composition: Constructive Lean 4 Universal Mutual-Information Decomposition proving bipartite subsystem entropies `(sA, sB)` and mutual information `iAB <= sA + sB` satisfy exact joint-entropy balance `(sA + sB - iAB) + iAB = sA + sB`, becoming uncorrelated product states (`iAB = 0`) iff `sA + sB - iAB = sA + sB`.

- **Original Paper:** Weiguang Cao, Zhi-Feng Zhang, Haruki Watanabe, [arXiv:2612.05798](https://arxiv.org/abs/2612.05798)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`af1aa6f479de6cde`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_therm_info_comp.py`](src/verify_therm_info_comp.py), [`lean/ThermInfoComp.lean`](lean/ThermInfoComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weiguang Cao, Zhi-Feng Zhang, Haruki Watanabe ([arXiv:2612.05798](https://arxiv.org/abs/2612.05798), *Thermal phases distinguished by information composition*) study Thermal phases distinguished by information composition.

## Our Verified Contribution

1. **Universal Mutual-Information Decomposition proving bipartite subsystem entropies `(sA, sB)` and mutual information `iAB <= sA + sB` satisfy exact joint-entropy balance `(sA + sB - iAB) + iAB = sA + sB`, becoming uncorrelated product states (`iAB = 0`) iff `sA + sB - iAB = sA + sB`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Thermal-Phase Mutual-Information Subadditivity Identity) (Python `0/0/0`, `af1aa6f479de6cde`):** exact-Q/integer verification.
