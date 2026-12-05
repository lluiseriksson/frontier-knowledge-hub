# Sweep #5802 — Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy: Constructive Lean 4 Universal Activation-Barrier Decomposition proving endothermic reaction levels `eReact <= eProd <= eTS` obey `eReact <= eTS` and exact forward-barrier identity `(eTS - eReact) = (eTS - eProd) + (eProd - eReact)` (`arXiv:2612.05372`)

- **Date (UTC):** 2026-12-05T03:24:51Z
- **Original author(s):** Xinyi Wu, Xiao Liu, Martin Head-Gordon, Lixue Cheng, Zhilong Song ([arXiv:2612.05372](https://arxiv.org/abs/2612.05372))
- **Contribution:** `contributions/2026-12-04_cc-react-energy-lean` (#5626)
- **Verification:** Python `0/0/0` (`e27a7c557105f848`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Activation-Barrier Decomposition proving endothermic reaction levels `eReact <= eProd <= eTS` obey `eReact <= eTS` and exact forward-barrier identity `(eTS - eReact) = (eTS - eProd) + (eProd - eReact)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Coupled-Cluster Reaction-Pathway Barrier Thermodynamic Identity) (`0/0/0`):** exact arithmetic audit (`e27a7c557105f848`).
