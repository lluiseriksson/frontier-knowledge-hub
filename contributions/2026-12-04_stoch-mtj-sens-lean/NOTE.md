# Magnetic Field Sensing with Actuated Stochastic Magnetic Tunnel Junctions: Constructive Lean 4 Universal Two-State MTJ Dwell Conservation proving total telegraph-signal observation window `tot = tP + tAP` with nonzero antiparallel dwell `1 <= tAP` satisfies `tP < tot` and `tot - tP = tAP`.

- **Original Paper:** Sohum Udani, Troy Criss, Andrew Haas et al., [arXiv:2611.38256](https://arxiv.org/abs/2611.38256)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`388f933b59dcb454`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stoch_mtj_sens.py`](src/verify_stoch_mtj_sens.py), [`lean/StochMtjSens.lean`](lean/StochMtjSens.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sohum Udani, Troy Criss, Andrew Haas et al. ([arXiv:2611.38256](https://arxiv.org/abs/2611.38256), *Magnetic Field Sensing with Actuated Stochastic Magnetic Tunnel Junctions*) study Magnetic Field Sensing with Actuated Stochastic Magnetic Tunnel Junctions.

## Our Verified Contribution

1. **Universal Two-State MTJ Dwell Conservation proving total telegraph-signal observation window `tot = tP + tAP` with nonzero antiparallel dwell `1 <= tAP` satisfies `tP < tot` and `tot - tP = tAP`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stochastic Magnetic-Tunnel-Junction Parallel/Antiparallel Dwell-Time Conservation) (Python `0/0/0`, `388f933b59dcb454`):** exact-Q/integer verification.
