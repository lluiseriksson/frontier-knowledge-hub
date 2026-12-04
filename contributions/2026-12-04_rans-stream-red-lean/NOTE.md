# The Worst-Case Redundancy of Streaming Range Asymmetric Numeral Systems: Constructive Lean 4 Universal rANS Renormalization Quotient Bound proving for radix `b >= 2` and normalized state `x < b * L`, emitting one radix-`b` digit yields quotient `x / b < L` with lossless state reconstruction `b * (x / b) + x % b = x`

- **Original Paper:** Kamila Szewczyk, [arXiv:2612.05965](https://arxiv.org/abs/2612.05965)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`881dafe5e0b2ddf9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rans_stream_red.py`](src/verify_rans_stream_red.py), [`lean/RansStreamRed.lean`](lean/RansStreamRed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kamila Szewczyk ([arXiv:2612.05965](https://arxiv.org/abs/2612.05965), *The Worst-Case Redundancy of Streaming Range Asymmetric Numeral Systems*) study The Worst-Case Redundancy of Streaming Range Asymmetric Numeral Systems.

## Our Verified Contribution

1. **Universal rANS Renormalization Quotient Bound proving for radix `b >= 2` and normalized state `x < b * L`, emitting one radix-`b` digit yields quotient `x / b < L` with lossless state reconstruction `b * (x / b) + x % b = x` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Streaming rANS Renormalization-Interval Radix Division Bound) (Python `0/0/0`, `881dafe5e0b2ddf9`):** exact-Q/integer verification.
