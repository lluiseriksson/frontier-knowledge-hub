# Evaluating Synthetic Datasets for Sound Event Localization Models: Constructive Lean 4 Universal 3D Euclidean chord-distance expansion (`||u - v||^2 = ||u||^2 + ||v||^2 - 2*(u . v)`) proving monotonic correspondence between inner-product angular alignment and 3D localization error

- **Original Paper:** Christopher Ick, Yi Wu, Magdalena Fuentes, Brian McFee, [arXiv:2612.00250](https://arxiv.org/abs/2612.00250)
- **Date (UTC):** 2026-12-04T02:34:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b8227d08615d55d8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seld_synth_domgap.py`](src/verify_seld_synth_domgap.py), [`lean/SeldSynthDomgap.lean`](lean/SeldSynthDomgap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christopher Ick, Yi Wu, Magdalena Fuentes, Brian McFee ([arXiv:2612.00250](https://arxiv.org/abs/2612.00250), *Evaluating Synthetic Datasets for Sound Event Localization Models*) study Evaluating Synthetic Datasets for Sound Event Localization Models.

## Our Verified Contribution

1. **Universal 3D Euclidean chord-distance expansion (`||u - v||^2 = ||u||^2 + ||v||^2 - 2*(u . v)`) proving monotonic correspondence between inner-product angular alignment and 3D localization error (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sound Event Localization 3D Unit-Sphere Chord-Distance Law) (Python `0/0/0`, `b8227d08615d55d8`):** exact-Q/integer verification.
