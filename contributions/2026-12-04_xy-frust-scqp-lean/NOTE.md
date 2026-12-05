# Programmable Frustrated XY Magnets on a Superconducting Quantum Processor: Constructive Lean 4 Universal Frustrated-Bond Energy Split proving satisfied bonds `eSat` and frustrated bonds `eFrust < eSat` sum to `eSat + eFrust` with positive net ferromagnetic surplus `1 <= eSat - eFrust` and exact identity `(eSat - eFrust) + 2 * eFrust = eSat + eFrust`.

- **Original Paper:** Andreas Feuerpfeil, Johannes Motruk, Dmitry Abanin, Nikita Astrakhantsev, [arXiv:2612.04489](https://arxiv.org/abs/2612.04489)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc095bf2c87aa7d3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_xy_frust_scqp.py`](src/verify_xy_frust_scqp.py), [`lean/XyFrustScqp.lean`](lean/XyFrustScqp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Andreas Feuerpfeil, Johannes Motruk, Dmitry Abanin, Nikita Astrakhantsev ([arXiv:2612.04489](https://arxiv.org/abs/2612.04489), *Programmable Frustrated XY Magnets on a Superconducting Quantum Processor*) study Programmable Frustrated XY Magnets on a Superconducting Quantum Processor.

## Our Verified Contribution

1. **Universal Frustrated-Bond Energy Split proving satisfied bonds `eSat` and frustrated bonds `eFrust < eSat` sum to `eSat + eFrust` with positive net ferromagnetic surplus `1 <= eSat - eFrust` and exact identity `(eSat - eFrust) + 2 * eFrust = eSat + eFrust`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Frustrated XY Quantum-Processor Bond Satisfaction Partition) (Python `0/0/0`, `bc095bf2c87aa7d3`):** exact-Q/integer verification.
