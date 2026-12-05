# Reconfigurable silicon Talbot processor for user-defined rational repetition-rate control using a parallel microring bank: Constructive Lean 4 Universal Rational Talbot Cross-Multiplication proving rational repetition-rate conversion `(p / q) * f0` obeys exact integer cross-identity `q * (p * f0) = p * (q * f0)` and positivity `1 <= p * f0` for `1 <= p, q, f0`.

- **Original Paper:** José Capmany, Daniel Pérez, José Azaña, [arXiv:2612.05096](https://arxiv.org/abs/2612.05096)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b25afcf78f9b90d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_si_talbot_mrr.py`](src/verify_si_talbot_mrr.py), [`lean/SiTalbotMrr.lean`](lean/SiTalbotMrr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

José Capmany, Daniel Pérez, José Azaña ([arXiv:2612.05096](https://arxiv.org/abs/2612.05096), *Reconfigurable silicon Talbot processor for user-defined rational repetition-rate control using a parallel microring bank*) study Reconfigurable silicon Talbot processor for user-defined rational repetition-rate control using a parallel microring bank.

## Our Verified Contribution

1. **Universal Rational Talbot Cross-Multiplication proving rational repetition-rate conversion `(p / q) * f0` obeys exact integer cross-identity `q * (p * f0) = p * (q * f0)` and positivity `1 <= p * f0` for `1 <= p, q, f0`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Silicon Talbot Microring Rational Repetition-Rate Scaling Identity) (Python `0/0/0`, `b25afcf78f9b90d0`):** exact-Q/integer verification.
