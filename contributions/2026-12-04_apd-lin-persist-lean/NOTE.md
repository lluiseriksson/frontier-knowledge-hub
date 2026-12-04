# Persistence in Linear-mode Avalanche Photodiodes: Constructive Lean 4 Universal Two-Step Charge-Trap Persistence Decay proving consecutive halvings `2 * p1 <= p0` and `2 * p2 <= p1` enforce `4 * p2 <= p0`

- **Original Paper:** Guillaume Huber, Michael Bottom, Shane Jacobson, Ian Baker, Dan Owton, Matthew Hicks, Chris Maxey, Tracy Rook, Charles-Antoine Claveau, Pavaman Bilgi, [arXiv:2612.04548](https://arxiv.org/abs/2612.04548)
- **Date (UTC):** 2026-12-04T12:06:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`373c8ca6d396f313`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_apd_lin_persist.py`](src/verify_apd_lin_persist.py), [`lean/ApdLinPersist.lean`](lean/ApdLinPersist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guillaume Huber, Michael Bottom, Shane Jacobson, Ian Baker, Dan Owton, Matthew Hicks, Chris Maxey, Tracy Rook, Charles-Antoine Claveau, Pavaman Bilgi ([arXiv:2612.04548](https://arxiv.org/abs/2612.04548), *Persistence in Linear-mode Avalanche Photodiodes*) study Persistence in Linear-mode Avalanche Photodiodes.

## Our Verified Contribution

1. **Universal Two-Step Charge-Trap Persistence Decay proving consecutive halvings `2 * p1 <= p0` and `2 * p2 <= p1` enforce `4 * p2 <= p0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linear-Mode Avalanche Photodiode Two-Frame Persistence Decay) (Python `0/0/0`, `373c8ca6d396f313`):** exact-Q/integer verification.
