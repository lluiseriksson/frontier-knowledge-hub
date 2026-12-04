# Sharp Sample Complexity for Lyapunov-Based Control of Unknown Systems: Constructive Lean 4 Universal discrete-time Lyapunov contraction bound proving positive decay margin `1 <= d` with `vNext + d <= vCurr` implies strict energy decrease (`vNext < vCurr`) and lower-bounds step drop (`d <= vCurr - vNext`)

- **Original Paper:** Abbasali Koochakzadeh, Joseph G. Makin, [arXiv:2612.00518](https://arxiv.org/abs/2612.00518)
- **Date (UTC):** 2026-12-04T07:17:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e9ba96560921694`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lyap_sharp_sample.py`](src/verify_lyap_sharp_sample.py), [`lean/LyapSharpSample.lean`](lean/LyapSharpSample.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Abbasali Koochakzadeh, Joseph G. Makin ([arXiv:2612.00518](https://arxiv.org/abs/2612.00518), *Sharp Sample Complexity for Lyapunov-Based Control of Unknown Systems*) study Sharp Sample Complexity for Lyapunov-Based Control of Unknown Systems.

## Our Verified Contribution

1. **Universal discrete-time Lyapunov contraction bound proving positive decay margin `1 <= d` with `vNext + d <= vCurr` implies strict energy decrease (`vNext < vCurr`) and lower-bounds step drop (`d <= vCurr - vNext`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lyapunov-Based Control Strict One-Step Energy-Descent Certificate) (Python `0/0/0`, `9e9ba96560921694`):** exact-Q/integer verification.
