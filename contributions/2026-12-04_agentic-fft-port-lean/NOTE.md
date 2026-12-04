# Faster than the West: agentic engineering of a portable fast Fourier transform: Constructive Lean 4 Universal Radix-2 Butterfly Conservation Identity proving `halfN` butterflies per stage over `stages` stages produce exact two-input throughput `2 * (halfN * stages) = (2 * halfN) * stages`

- **Original Paper:** Tobias Knopp, [arXiv:2612.00427](https://arxiv.org/abs/2612.00427)
- **Date (UTC):** 2026-12-04T12:06:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e6e5da32fc828937`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agentic_fft_port.py`](src/verify_agentic_fft_port.py), [`lean/AgenticFftPort.lean`](lean/AgenticFftPort.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tobias Knopp ([arXiv:2612.00427](https://arxiv.org/abs/2612.00427), *Faster than the West: agentic engineering of a portable fast Fourier transform*) study Faster than the West: agentic engineering of a portable fast Fourier transform.

## Our Verified Contribution

1. **Universal Radix-2 Butterfly Conservation Identity proving `halfN` butterflies per stage over `stages` stages produce exact two-input throughput `2 * (halfN * stages) = (2 * halfN) * stages` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Portable Radix-2 FFT Butterfly Operation Conservation Identity) (Python `0/0/0`, `e6e5da32fc828937`):** exact-Q/integer verification.
