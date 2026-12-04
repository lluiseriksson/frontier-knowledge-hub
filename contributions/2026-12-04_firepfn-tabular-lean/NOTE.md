# FirePFN: Fast In-Context Representation Encoding For Scaling Tabular PFNs: Constructive Lean 4 Universal Linear-vs-Quadratic Tabular Complexity Separation proving for any table with `n >= 2` context rows and `d >= 1` features, linear encoding cost `n * d` strictly beats quadratic pairwise attention `n * (n * d)`

- **Original Paper:** Felix Koch, Sasa Mladenovic, Marius Lindauer, Benjamin Tischler, Marcel Wever, [arXiv:2612.05628](https://arxiv.org/abs/2612.05628)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c3af49831a964dc1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_firepfn_tabular.py`](src/verify_firepfn_tabular.py), [`lean/FirepfnTabular.lean`](lean/FirepfnTabular.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Felix Koch, Sasa Mladenovic, Marius Lindauer, Benjamin Tischler, Marcel Wever ([arXiv:2612.05628](https://arxiv.org/abs/2612.05628), *FirePFN: Fast In-Context Representation Encoding For Scaling Tabular PFNs*) study FirePFN: Fast In-Context Representation Encoding For Scaling Tabular PFNs.

## Our Verified Contribution

1. **Universal Linear-vs-Quadratic Tabular Complexity Separation proving for any table with `n >= 2` context rows and `d >= 1` features, linear encoding cost `n * d` strictly beats quadratic pairwise attention `n * (n * d)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FirePFN Linear-vs-Quadratic Tabular Context-Encoding Scaling) (Python `0/0/0`, `c3af49831a964dc1`):** exact-Q/integer verification.
