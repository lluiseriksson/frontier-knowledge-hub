# Sweep #7221 — The oxygen cold trap in protoplanetary discs: Constructive Lean 4 Universal Oxygen Phase Conservation proving total disc oxygen inventory `oTot` split between cold-trapped water-ice grains `oIce` and residual gas-phase oxygen `1 <= oGas` (`oIce + oGas = oTot`) satisfies `oIce < oTot` and `oTot - oIce = oGas`. (`arXiv:2611.34867`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Peter Woitke ([arXiv:2611.34867](https://arxiv.org/abs/2611.34867))
- **Contribution:** `contributions/2026-12-04_ppd-oxy-ctrap-lean` (#6959)
- **Verification:** Python `0/0/0` (`890a7deaf8bd7aee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Oxygen Phase Conservation proving total disc oxygen inventory `oTot` split between cold-trapped water-ice grains `oIce` and residual gas-phase oxygen `1 <= oGas` (`oIce + oGas = oTot`) satisfies `oIce < oTot` and `oTot - oIce = oGas`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Protoplanetary-Disc Oxygen Cold-Trap Ice-Sequestered vs Gas-Phase Budget) (`0/0/0`):** exact arithmetic audit (`890a7deaf8bd7aee`).
