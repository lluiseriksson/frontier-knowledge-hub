# MobSys1-Bench: Benchmarking Decision Models for Next-Location Prediction: Constructive Lean 4 Universal top-k mobility recall law proving whenever top-1 hits `h1` are included in top-5 hits `h5` within `N` trajectories (`h1 <= h5` and `h5 <= N`), top-5 misses never exceed top-1 misses (`N - h5 <= N - h1`)

- **Original Paper:** Ciro Beneduce, Bruno Lepri, Massimiliano Luca, [arXiv:2612.01275](https://arxiv.org/abs/2612.01275)
- **Date (UTC):** 2026-12-04T09:45:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`43945d0c60715cb2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mobsys1_next_loc.py`](src/verify_mobsys1_next_loc.py), [`lean/Mobsys1NextLoc.lean`](lean/Mobsys1NextLoc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ciro Beneduce, Bruno Lepri, Massimiliano Luca ([arXiv:2612.01275](https://arxiv.org/abs/2612.01275), *MobSys1-Bench: Benchmarking Decision Models for Next-Location Prediction*) study MobSys1-Bench: Benchmarking Decision Models for Next-Location Prediction.

## Our Verified Contribution

1. **Universal top-k mobility recall law proving whenever top-1 hits `h1` are included in top-5 hits `h5` within `N` trajectories (`h1 <= h5` and `h5 <= N`), top-5 misses never exceed top-1 misses (`N - h5 <= N - h1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MobSys1-Bench Next-Location Top-K Recall Monotonicity) (Python `0/0/0`, `43945d0c60715cb2`):** exact-Q/integer verification.
