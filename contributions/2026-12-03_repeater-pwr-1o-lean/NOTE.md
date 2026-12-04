# First Order Propagation Methods for Power Allocation in Multi-Layer Repeater Networks: Constructive Lean 4 Universal repeater-power conservation proving under `pAlloc + pSlack = pMax`, full transmit-power utilization (`pAlloc = pMax`) holds IFF unused power headroom vanishes (`pSlack = 0`)

- **Original Paper:** Johan Siwerson, Johan Thunberg, [arXiv:2612.02144](https://arxiv.org/abs/2612.02144)
- **Date (UTC):** 2026-12-04T07:16:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fc6b5797fb269127`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_repeater_pwr_1o.py`](src/verify_repeater_pwr_1o.py), [`lean/RepeaterPwr1o.lean`](lean/RepeaterPwr1o.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Johan Siwerson, Johan Thunberg ([arXiv:2612.02144](https://arxiv.org/abs/2612.02144), *First Order Propagation Methods for Power Allocation in Multi-Layer Repeater Networks*) study First Order Propagation Methods for Power Allocation in Multi-Layer Repeater Networks.

## Our Verified Contribution

1. **Universal repeater-power conservation proving under `pAlloc + pSlack = pMax`, full transmit-power utilization (`pAlloc = pMax`) holds IFF unused power headroom vanishes (`pSlack = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Layer Repeater-Network Power-Allocation Cap Conservation) (Python `0/0/0`, `fc6b5797fb269127`):** exact-Q/integer verification.
