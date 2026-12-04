# Unified Open-Source Framework for Macroscopic Traffic Flow Modelling on Highway Networks: Constructive Lean 4 Universal Two-Cell Highway Conservation proving transferring `f12` vehicles from upstream cell `n1` to downstream cell `n2` with external inflow `qIn` and exit `qOut` (`n1' + f12 = n1 + qIn`, `n2' + qOut = n2 + f12`) conserves total corridor vehicles `n1' + n2' + qOut = n1 + n2 + qIn`

- **Original Paper:** Julius Schlapbach, Michail A. Makridis, Anastasios Kouvelas, [arXiv:2612.05510](https://arxiv.org/abs/2612.05510)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5645ab3a382b66cf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_macro_hwy_flow.py`](src/verify_macro_hwy_flow.py), [`lean/MacroHwyFlow.lean`](lean/MacroHwyFlow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Julius Schlapbach, Michail A. Makridis, Anastasios Kouvelas ([arXiv:2612.05510](https://arxiv.org/abs/2612.05510), *Unified Open-Source Framework for Macroscopic Traffic Flow Modelling on Highway Networks*) study Unified Open-Source Framework for Macroscopic Traffic Flow Modelling on Highway Networks.

## Our Verified Contribution

1. **Universal Two-Cell Highway Conservation proving transferring `f12` vehicles from upstream cell `n1` to downstream cell `n2` with external inflow `qIn` and exit `qOut` (`n1' + f12 = n1 + qIn`, `n2' + qOut = n2 + f12`) conserves total corridor vehicles `n1' + n2' + qOut = n1 + n2 + qIn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Macroscopic Highway Cell-Transmission-Model Two-Cell Vehicle Conservation) (Python `0/0/0`, `5645ab3a382b66cf`):** exact-Q/integer verification.
