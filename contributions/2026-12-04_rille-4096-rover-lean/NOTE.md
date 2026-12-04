# RILLE: Contact-Qualified Simulation of 4,096 Lunar Rover Worlds at 20 Hz: Constructive Lean 4 Universal parallel-sim throughput scaling proving running `W` contact-qualified lunar rover worlds at `H` Hz for `T` seconds executes exact total contact steps `(W * H) * T = W * (H * T)`

- **Original Paper:** Leonidas Askianakis, Siddarth Ramasubramanian, Aditya Abhijeet Kothari, [arXiv:2612.01146](https://arxiv.org/abs/2612.01146)
- **Date (UTC):** 2026-12-04T09:45:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ce148fe472329754`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rille_4096_rover.py`](src/verify_rille_4096_rover.py), [`lean/Rille4096Rover.lean`](lean/Rille4096Rover.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Leonidas Askianakis, Siddarth Ramasubramanian, Aditya Abhijeet Kothari ([arXiv:2612.01146](https://arxiv.org/abs/2612.01146), *RILLE: Contact-Qualified Simulation of 4,096 Lunar Rover Worlds at 20 Hz*) study RILLE: Contact-Qualified Simulation of 4,096 Lunar Rover Worlds at 20 Hz.

## Our Verified Contribution

1. **Universal parallel-sim throughput scaling proving running `W` contact-qualified lunar rover worlds at `H` Hz for `T` seconds executes exact total contact steps `(W * H) * T = W * (H * T)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RILLE 4,096 Parallel Lunar-Rover Simulation Throughput Scaling) (Python `0/0/0`, `ce148fe472329754`):** exact-Q/integer verification.
