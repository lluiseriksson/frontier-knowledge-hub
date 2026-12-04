# Dynamic Reconfiguration in Low-Voltage Distribution Networks: Phase Balancing at Customer Level: Constructive Lean 4 Universal 3-Phase Load-Transfer Invariant proving shifting `d >= 1` (`2 * d <= L1 - L2`) from heavy phase `L1` to light phase `L2` conserves total feeder load `(L1 - d) + (L2 + d) + L3 = L1 + L2 + L3` while strictly reducing phase spread `(L1 - d) - (L2 + d) < L1 - L2` by exact `2 * d`

- **Original Paper:** Rémy Cleenwerck, [arXiv:2612.05641](https://arxiv.org/abs/2612.05641)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1106c1a367568210`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lv_phase_bal.py`](src/verify_lv_phase_bal.py), [`lean/LvPhaseBal.lean`](lean/LvPhaseBal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rémy Cleenwerck ([arXiv:2612.05641](https://arxiv.org/abs/2612.05641), *Dynamic Reconfiguration in Low-Voltage Distribution Networks: Phase Balancing at Customer Level*) study Dynamic Reconfiguration in Low-Voltage Distribution Networks: Phase Balancing at Customer Level.

## Our Verified Contribution

1. **Universal 3-Phase Load-Transfer Invariant proving shifting `d >= 1` (`2 * d <= L1 - L2`) from heavy phase `L1` to light phase `L2` conserves total feeder load `(L1 - d) + (L2 + d) + L3 = L1 + L2 + L3` while strictly reducing phase spread `(L1 - d) - (L2 + d) < L1 - L2` by exact `2 * d` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Voltage 3-Phase Load-Reconfiguration Total-Load Conservation & Spread Reduction) (Python `0/0/0`, `1106c1a367568210`):** exact-Q/integer verification.
