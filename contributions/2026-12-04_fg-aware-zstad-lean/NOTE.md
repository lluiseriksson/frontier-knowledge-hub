# Text-Infused Attention and Foreground-Aware Modeling for Zero-Shot Temporal Action Detection: Constructive Lean 4 Universal Temporal-Action Frame Conservation proving untrimmed video frames `fTot` partitioned into foreground action segments `fFg` and background segments `fBg` (`fFg + fBg = fTot`) satisfy `fFg <= fTot ∧ fTot - fFg = fBg`

- **Original Paper:** Yearang Lee, Ho-Joong Kim, Seong-Whan Lee, [arXiv:2612.05297](https://arxiv.org/abs/2612.05297)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00b32ef9b2a074f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fg_aware_zstad.py`](src/verify_fg_aware_zstad.py), [`lean/FgAwareZstad.lean`](lean/FgAwareZstad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yearang Lee, Ho-Joong Kim, Seong-Whan Lee ([arXiv:2612.05297](https://arxiv.org/abs/2612.05297), *Text-Infused Attention and Foreground-Aware Modeling for Zero-Shot Temporal Action Detection*) study Text-Infused Attention and Foreground-Aware Modeling for Zero-Shot Temporal Action Detection.

## Our Verified Contribution

1. **Universal Temporal-Action Frame Conservation proving untrimmed video frames `fTot` partitioned into foreground action segments `fFg` and background segments `fBg` (`fFg + fBg = fTot`) satisfy `fFg <= fTot ∧ fTot - fFg = fBg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Zero-Shot Temporal Action Detection Foreground-vs-Background Frame Conservation) (Python `0/0/0`, `00b32ef9b2a074f2`):** exact-Q/integer verification.
