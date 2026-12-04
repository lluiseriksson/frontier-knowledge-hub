# The Minimum Area Translation Cover for Planar Sets of Diameter One: Constructive Lean 4 Verification

- **Original Paper:** Akatsuki Nishioka, [arXiv:github:nishioka97/minimum-area-translation-cover-proof](https://arxiv.org/abs/github:nishioka97/minimum-area-translation-cover-proof)
- **Date (UTC):** 2026-12-04T04:50:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7a623b449ee72af0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_duff_trunc_sq_cover.py`](src/verify_duff_trunc_sq_cover.py), [`lean/DuffTruncSqCover.lean`](lean/DuffTruncSqCover.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Akatsuki Nishioka ([github:nishioka97/minimum-area-translation-cover-proof](https://github.com/nishioka97/minimum-area-translation-cover-proof), *The Minimum Area Translation Cover for Planar Sets of Diameter One*) prove that Duff's truncated unit square (area pi/6 + 2*sqrt(3) - 3) uniquely minimizes planar translation covers for diameter-one sets.

## Our Verified Contribution

1. **Universal constructive rational-bracketing theorem proving for any rational upper bounds `piU / D <= 314160 / 100000` and `sU / D <= 173206 / 100000`, Duff's truncated unit square area `pi/6 + 2*sqrt(3) - 3` strictly beats the unit square (`< 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `7a623b449ee72af0`):** zero-float independent verification.
