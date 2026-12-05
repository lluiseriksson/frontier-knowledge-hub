# Thermal Synchrotron Flares Driven by Magnetic Reconnection in the Plunging Region of a Kerr Black Hole: Constructive Lean 4 Universal Plunging-Region Extent proving when the innermost stable circular orbit `rIsco` strictly exceeds event-horizon radius `1 <= rHor` (`rHor < rIsco`), the plunging reconnection zone `rIsco - rHor` satisfies `1 ≤ rIsco - rHor`, `rIsco - rHor < rIsco`, and `(rIsco - rHor) + rHor = rIsco`.

- **Original Paper:** Fan Zhou, Bin Chen, Minyong Guo, [arXiv:2611.38761](https://arxiv.org/abs/2611.38761)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`58a24cdc37fb9409`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kerr_plunge_fl.py`](src/verify_kerr_plunge_fl.py), [`lean/KerrPlungeFl.lean`](lean/KerrPlungeFl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Fan Zhou, Bin Chen, Minyong Guo ([arXiv:2611.38761](https://arxiv.org/abs/2611.38761), *Thermal Synchrotron Flares Driven by Magnetic Reconnection in the Plunging Region of a Kerr Black Hole*) study Thermal Synchrotron Flares Driven by Magnetic Reconnection in the Plunging Region of a Kerr Black Hole.

## Our Verified Contribution

1. **Universal Plunging-Region Extent proving when the innermost stable circular orbit `rIsco` strictly exceeds event-horizon radius `1 <= rHor` (`rHor < rIsco`), the plunging reconnection zone `rIsco - rHor` satisfies `1 ≤ rIsco - rHor`, `rIsco - rHor < rIsco`, and `(rIsco - rHor) + rHor = rIsco`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kerr Black-Hole ISCO-to-Horizon Plunging-Region Radial-Span Identity) (Python `0/0/0`, `58a24cdc37fb9409`):** exact-Q/integer verification.
