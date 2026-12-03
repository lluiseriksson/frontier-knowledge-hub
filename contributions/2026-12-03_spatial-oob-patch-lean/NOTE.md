# Blocked Is Not Fixed: Validating C/C++ Spatial Out-of-Bounds Patches with Counterexamples and Runtime Evidence: Constructive Lean 4 Universal spatial memory-slice bounds-safety theorem

- **Original Paper:** Yi Chen, HaiQuan Wang, Shihao Li, Yun Bian, Zhe Cui, [arXiv:2612.01207](https://arxiv.org/abs/2612.01207)
- **Date (UTC):** 2026-12-03T21:00:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6abbe23bfad6546b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spatial_oob_patch.py`](src/verify_spatial_oob_patch.py), [`lean/SpatialOobPatch.lean`](lean/SpatialOobPatch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Chen, HaiQuan Wang, Shihao Li, Yun Bian, Zhe Cui ([arXiv:2612.01207](https://arxiv.org/abs/2612.01207), *Blocked Is Not Fixed: Validating C/C++ Spatial Out-of-Bounds Patches with Counterexamples and Runtime Evidence*) study Blocked Is Not Fixed: Validating C/C++ Spatial Out-of-Bounds Patches with Counterexamples and Runtime Evidence.

## Our Verified Contribution

1. **Universal spatial memory-slice bounds-safety theorem (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (C/C++ Spatial Out-of-Bounds Patch Validation: Exact Buffer-Slice Safety Invariant) (Python `0/0/0`, `6abbe23bfad6546b`):** exact-Q/integer verification.
