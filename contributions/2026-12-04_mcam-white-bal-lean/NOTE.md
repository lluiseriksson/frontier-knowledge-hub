# Multi-Camera for Multi-Illuminant White Balance: Constructive Lean 4 Universal Dual-Camera Illuminant Consensus Envelope proving weighted illuminant gain `w1 * g1 + w2 * g2` stays bounded between `(w1 + w2) * min g1 g2` and `(w1 + w2) * max g1 g2`

- **Original Paper:** Sara Lumbreras-Navarro, David Serrano-Lozano, Michael S. Brown, Maria Vanrell, Javier Vazquez-Corral, [arXiv:2612.05766](https://arxiv.org/abs/2612.05766)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b28959759d98fe1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mcam_white_bal.py`](src/verify_mcam_white_bal.py), [`lean/McamWhiteBal.lean`](lean/McamWhiteBal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sara Lumbreras-Navarro, David Serrano-Lozano, Michael S. Brown, Maria Vanrell, Javier Vazquez-Corral ([arXiv:2612.05766](https://arxiv.org/abs/2612.05766), *Multi-Camera for Multi-Illuminant White Balance*) study Multi-Camera for Multi-Illuminant White Balance.

## Our Verified Contribution

1. **Universal Dual-Camera Illuminant Consensus Envelope proving weighted illuminant gain `w1 * g1 + w2 * g2` stays bounded between `(w1 + w2) * min g1 g2` and `(w1 + w2) * max g1 g2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Camera Multi-Illuminant White-Balance Gain Consensus Bound) (Python `0/0/0`, `6b28959759d98fe1`):** exact-Q/integer verification.
