# Cycle #2176 — MIRaCLE Water Radiolysis Atomic Conservation & G-Value Dose Source (`arXiv:2612.11334`)

- **Paper:** Fred J. Currell, Marcus Webb, *The Manchester Inhomogeneous Radiation Chemistry by Linear Expansions (MIRaCLE) Toolkit: From Homogeneous Water Radiolysis to Processes Involving Immersed Surfaces*, [`arXiv:2612.11334`](https://arxiv.org/abs/2612.11334) (`physics.chem-ph`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_radiolysis_stoichiometry_balance.py`](./verify_radiolysis_stoichiometry_balance.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/RadiolysisStoichiometryBalance.lean`](./lean/RadiolysisStoichiometryBalance.lean)

## Verified Core Results
1. **Homogeneous Water Radiolysis Stoichiometry (`H2O2`, `H2O`, `H2`):** Exact integer atom-conservation matrix verification for $2\mathrm{OH}^\bullet \to \mathrm{H}_2\mathrm{O}_2$, $\mathrm{H}^\bullet + \mathrm{OH}^\bullet \to \mathrm{H}_2\mathrm{O}$, and $2\mathrm{H}^\bullet \to \mathrm{H}_2$.
2. **Immersed Metal-Interface Yield Partition (`f in [0, 1]`):** Exact rational checks on $\mathrm{H}^+ + e_{\text{metal}}^- \to f\,\mathrm{H}^\bullet + \frac{1-f}{2}\mathrm{H}_2$ proving invariant total hydrogen stoichiometry $f + 2 \cdot \frac{1-f}{2} = 1$ and positive dose-rate source (`eq:paper-dose-source`).
