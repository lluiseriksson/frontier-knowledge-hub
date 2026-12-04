# Sweep #4478 — Faster than the West: agentic engineering of a portable fast Fourier transform: Constructive Lean 4 Universal Radix-2 Butterfly Conservation Identity proving `halfN` butterflies per stage over `stages` stages produce exact two-input throughput `2 * (halfN * stages) = (2 * halfN) * stages` (`arXiv:2612.00427`)

- **Date (UTC):** 2026-12-04T12:06:08Z
- **Original author(s):** Tobias Knopp ([arXiv:2612.00427](https://arxiv.org/abs/2612.00427))
- **Contribution:** `contributions/2026-12-04_agentic-fft-port-lean` (#4375)
- **Verification:** Python `0/0/0` (`e6e5da32fc828937`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Radix-2 Butterfly Conservation Identity proving `halfN` butterflies per stage over `stages` stages produce exact two-input throughput `2 * (halfN * stages) = (2 * halfN) * stages` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Portable Radix-2 FFT Butterfly Operation Conservation Identity) (`0/0/0`):** exact arithmetic audit (`e6e5da32fc828937`).
