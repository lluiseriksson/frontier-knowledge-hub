# Sweep #11903 — Rationality of Universal Determinant Functors on Vector-Free LCA Groups (`arXiv:2510.10816`, Cycle #1016)

- **Date:** 2026-12-06
- **Paper:** *Without real vector spaces all regulators are rational*, `arXiv:2510.10816` (`Algebraic K-Theory, Arithmetic Geometry & Locally Compact Abelian Groups`)
- **Contribution:** [#11172 — `contributions/2026-12-06_braunling_rational_haar_determinant/NOTE.md`](../contributions/2026-12-06_braunling_rational_haar_determinant/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11933` | **Lemma ID:** `LEM-2026-12-06-333316375`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_braunling_rational_haar_determinant.py`, `-W error`, 404 checks: exact Fraction zig-zag compact-open index ratios & p-adic scaling laws) + Lean 4.36.0 (`BraunlingRationalHaarDeterminant.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `22a2d7e976c06646e841fc0873caa8c8d42acf25ae39d1b2e6eca2166c58683a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Universal Rational Determinant Functor: constructs Ha^Q via root measures on compact-open subgroups C <= X with rational zig-zag transitions [C : C'] in Q_{>0}^x.
- Obstruction to Transcendental Regulators Without R: demonstrates that transcendental Tamagawa/Beilinson regulators cannot arise from LCA determinant functors without real vector space summands.
