# Sweep #3490 — Limiter-Aware Exponential Integration Framework for Accelerated Large-Signal Simulation of Grid-Following and Grid-Forming Converters: Constructive Lean 4 Universal stiff-ODE speedup bound proving taking `nExp < nStiff` large limiter-aware exponential steps across per-step cost `1 <= c` strictly reduces converter simulation time (`c * nExp < c * nStiff`) (`arXiv:2612.01300`)

- **Date (UTC):** 2026-12-04T07:17:11Z
- **Original author(s):** Florian Thomas Strebl, Noah Sippl, Andres Tarraso-Martinez, Catalin Gavriluta, Qianwen Xu ([arXiv:2612.01300](https://arxiv.org/abs/2612.01300))
- **Contribution:** `contributions/2026-12-03_lim-exp-conv-lean` (#3389)
- **Verification:** Python `0/0/0` (`ae5ba5e38bb01e36`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal stiff-ODE speedup bound proving taking `nExp < nStiff` large limiter-aware exponential steps across per-step cost `1 <= c` strictly reduces converter simulation time (`c * nExp < c * nStiff`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Limiter-Aware Exponential-Integration Converter-Simulation Cost Dominance) (`0/0/0`):** exact arithmetic audit (`ae5ba5e38bb01e36`).
