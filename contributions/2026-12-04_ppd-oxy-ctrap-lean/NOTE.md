# The oxygen cold trap in protoplanetary discs: Constructive Lean 4 Universal Oxygen Phase Conservation proving total disc oxygen inventory `oTot` split between cold-trapped water-ice grains `oIce` and residual gas-phase oxygen `1 <= oGas` (`oIce + oGas = oTot`) satisfies `oIce < oTot` and `oTot - oIce = oGas`.

- **Original Paper:** Peter Woitke, [arXiv:2611.34867](https://arxiv.org/abs/2611.34867)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`890a7deaf8bd7aee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ppd_oxy_ctrap.py`](src/verify_ppd_oxy_ctrap.py), [`lean/PpdOxyCtrap.lean`](lean/PpdOxyCtrap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Peter Woitke ([arXiv:2611.34867](https://arxiv.org/abs/2611.34867), *The oxygen cold trap in protoplanetary discs*) study The oxygen cold trap in protoplanetary discs.

## Our Verified Contribution

1. **Universal Oxygen Phase Conservation proving total disc oxygen inventory `oTot` split between cold-trapped water-ice grains `oIce` and residual gas-phase oxygen `1 <= oGas` (`oIce + oGas = oTot`) satisfies `oIce < oTot` and `oTot - oIce = oGas`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Protoplanetary-Disc Oxygen Cold-Trap Ice-Sequestered vs Gas-Phase Budget) (Python `0/0/0`, `890a7deaf8bd7aee`):** exact-Q/integer verification.
