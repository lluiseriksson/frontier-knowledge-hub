# Chaos in active particle memristive neurons: Constructive Lean 4 Universal Memristive-Firing Regime Partition proving splitting `tot` parameter-sweep cells into chaotic spiking `ch` and regular periodic firing `1 <= per` (`ch + per = tot`) yields `ch < tot` and `tot - ch = per`.

- **Original Paper:** Ying Quan, Fabio Marchesoni, Yunyun Li et al., [arXiv:2611.40509](https://arxiv.org/abs/2611.40509)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9652133b9d12bf88`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_act_memr_chaos.py`](src/verify_act_memr_chaos.py), [`lean/ActMemrChaos.lean`](lean/ActMemrChaos.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ying Quan, Fabio Marchesoni, Yunyun Li et al. ([arXiv:2611.40509](https://arxiv.org/abs/2611.40509), *Chaos in active particle memristive neurons*) study Chaos in active particle memristive neurons.

## Our Verified Contribution

1. **Universal Memristive-Firing Regime Partition proving splitting `tot` parameter-sweep cells into chaotic spiking `ch` and regular periodic firing `1 <= per` (`ch + per = tot`) yields `ch < tot` and `tot - ch = per`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Active-Particle Memristive-Neuron Chaotic/Periodic Phase-Space Partition) (Python `0/0/0`, `9652133b9d12bf88`):** exact-Q/integer verification.
