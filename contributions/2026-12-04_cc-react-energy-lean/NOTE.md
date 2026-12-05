# Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy: Constructive Lean 4 Universal Activation-Barrier Decomposition proving endothermic reaction levels `eReact <= eProd <= eTS` obey `eReact <= eTS` and exact forward-barrier identity `(eTS - eReact) = (eTS - eProd) + (eProd - eReact)`

- **Original Paper:** Xinyi Wu, Xiao Liu, Martin Head-Gordon, Lixue Cheng, Zhilong Song, [arXiv:2612.05372](https://arxiv.org/abs/2612.05372)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e27a7c557105f848`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cc_react_energy.py`](src/verify_cc_react_energy.py), [`lean/CcReactEnergy.lean`](lean/CcReactEnergy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xinyi Wu, Xiao Liu, Martin Head-Gordon, Lixue Cheng, Zhilong Song ([arXiv:2612.05372](https://arxiv.org/abs/2612.05372), *Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy*) study Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy.

## Our Verified Contribution

1. **Universal Activation-Barrier Decomposition proving endothermic reaction levels `eReact <= eProd <= eTS` obey `eReact <= eTS` and exact forward-barrier identity `(eTS - eReact) = (eTS - eProd) + (eProd - eReact)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Coupled-Cluster Reaction-Pathway Barrier Thermodynamic Identity) (Python `0/0/0`, `e27a7c557105f848`):** exact-Q/integer verification.
