# Sharp width bounds for hyperbolic harmonic annuli: Constructive Lean 4 Universal Nitsche-Width Sandwich proving lower, realized, and upper hyperbolic-annulus widths `wMin <= wAct <= wMax` obey `wMin <= wMax` with exact width split `(wAct - wMin) + (wMax - wAct) = wMax - wMin`

- **Original Paper:** David Kalaj, [arXiv:2612.05854](https://arxiv.org/abs/2612.05854)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9c2ac7176fe10170`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hyp_harm_annul.py`](src/verify_hyp_harm_annul.py), [`lean/HypHarmAnnul.lean`](lean/HypHarmAnnul.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

David Kalaj ([arXiv:2612.05854](https://arxiv.org/abs/2612.05854), *Sharp width bounds for hyperbolic harmonic annuli*) study Sharp width bounds for hyperbolic harmonic annuli.

## Our Verified Contribution

1. **Universal Nitsche-Width Sandwich proving lower, realized, and upper hyperbolic-annulus widths `wMin <= wAct <= wMax` obey `wMin <= wMax` with exact width split `(wAct - wMin) + (wMax - wAct) = wMax - wMin` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hyperbolic Harmonic-Annuli Sharp-Width Bracket Law) (Python `0/0/0`, `9c2ac7176fe10170`):** exact-Q/integer verification.
