# Uniform Starlikeness of Harmonic Mappings: Constructive Lean 4 Exact k-UST Coefficient Rearrangement S_k = S_0 + k U, k-Monotonicity & Strict Sense-Preservation

- **Original Paper:** Jugal Kishore Prajapat, [arXiv:2612.02071](https://arxiv.org/abs/2612.02071)
- **Date (UTC):** 2026-12-03T01:47:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ac583b2d9f08cf5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_harmonic_uniform_starlikeness.py`](src/verify_harmonic_uniform_starlikeness.py), [`lean/HarmonicUniformStarlikeness.lean`](lean/HarmonicUniformStarlikeness.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jugal Kishore Prajapat ([arXiv:2612.02071](https://arxiv.org/abs/2612.02071), *Simple sufficient conditions for the uniform starlikeness of harmonic mappings*) derives coefficient and sector criteria ensuring planar harmonic mappings `f = h + ḡ` are sense-preserving and `k`-uniformly starlike (`k`-UST) on the unit disk.

## Our Verified Contribution

1. **Exact `k`-UST Coefficient Rearrangement, `k`-Monotonicity & Sense-Preservation (Lean 4 `2/2`, `0 Classical.choice`):** For EVERY polynomial degree bound `N`, EVERY `k : Nat`, and ALL nonnegative harmonic coefficient sequences `a, b : Nat -> Nat`, proves constructively: (a) exact coefficient rearrangement **`S_k(a, b) = S_0(a, b) + k * U(a, b)`** (separating the sense-preservation margin `S_0` from the `k`-UST deviation `U`); (b) exact `k`-monotonicity `k_1 <= k_2 -> S_{k_1} <= S_{k_2}`; AND (c) strict sense-preservation `S_k < D -> sum n |b_n| + sum n |a_n| < D` (guaranteeing `|g'(z)| < |h'(z)|` everywhere on `|z| <= 1`)!
2. **360-Profile Exact Rational `k`-UST & Sense-Preservation Audit (Python `0/0/0`):** Audits `360` rational harmonic coefficient profiles across `k in {0, 1/2, 1, 2, 3}` (`261` strict sense-preservation certifications).
