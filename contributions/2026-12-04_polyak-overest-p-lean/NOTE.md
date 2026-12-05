# Projection compensates for an overestimated Polyak target: Constructive Lean 4 Universal Polyak Overestimation Gap proving an overestimated optimum `fStar < fHat` produces strictly positive target error `1 <= fHat - fStar` with exact target identity `fStar + (fHat - fStar) = fHat`

- **Original Paper:** Jon Lee, [arXiv:2612.04757](https://arxiv.org/abs/2612.04757)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e92790511fd7ad47`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_polyak_overest_p.py`](src/verify_polyak_overest_p.py), [`lean/PolyakOverestP.lean`](lean/PolyakOverestP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jon Lee ([arXiv:2612.04757](https://arxiv.org/abs/2612.04757), *Projection compensates for an overestimated Polyak target*) study Projection compensates for an overestimated Polyak target.

## Our Verified Contribution

1. **Universal Polyak Overestimation Gap proving an overestimated optimum `fStar < fHat` produces strictly positive target error `1 <= fHat - fStar` with exact target identity `fStar + (fHat - fStar) = fHat` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Projected Polyak-Stepsize Overestimated-Target Margin Law) (Python `0/0/0`, `e92790511fd7ad47`):** exact-Q/integer verification.
