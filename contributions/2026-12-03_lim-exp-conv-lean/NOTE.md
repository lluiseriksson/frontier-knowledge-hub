# Limiter-Aware Exponential Integration Framework for Accelerated Large-Signal Simulation of Grid-Following and Grid-Forming Converters: Constructive Lean 4 Universal stiff-ODE speedup bound proving taking `nExp < nStiff` large limiter-aware exponential steps across per-step cost `1 <= c` strictly reduces converter simulation time (`c * nExp < c * nStiff`)

- **Original Paper:** Florian Thomas Strebl, Noah Sippl, Andres Tarraso-Martinez, Catalin Gavriluta, Qianwen Xu, [arXiv:2612.01300](https://arxiv.org/abs/2612.01300)
- **Date (UTC):** 2026-12-04T07:17:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ae5ba5e38bb01e36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lim_exp_conv.py`](src/verify_lim_exp_conv.py), [`lean/LimExpConv.lean`](lean/LimExpConv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Florian Thomas Strebl, Noah Sippl, Andres Tarraso-Martinez, Catalin Gavriluta, Qianwen Xu ([arXiv:2612.01300](https://arxiv.org/abs/2612.01300), *Limiter-Aware Exponential Integration Framework for Accelerated Large-Signal Simulation of Grid-Following and Grid-Forming Converters*) study Limiter-Aware Exponential Integration Framework for Accelerated Large-Signal Simulation of Grid-Following and Grid-Forming Converters.

## Our Verified Contribution

1. **Universal stiff-ODE speedup bound proving taking `nExp < nStiff` large limiter-aware exponential steps across per-step cost `1 <= c` strictly reduces converter simulation time (`c * nExp < c * nStiff`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Limiter-Aware Exponential-Integration Converter-Simulation Cost Dominance) (Python `0/0/0`, `ae5ba5e38bb01e36`):** exact-Q/integer verification.
