# A reaction-rate criterion for the retention of metastable inorganic polymorphs: Constructive Lean 4 Universal Kinetic-Trapping Margin proving quench rate `kDec < kQuench` exceeding polymorph transformation rate leaves strictly positive kinetic retention margin `1 <= kQuench - kDec` with exact rate balance `kDec + (kQuench - kDec) = kQuench`.

- **Original Paper:** Haiwen Dai, Kedar Hippalgaonkar, [arXiv:2612.04795](https://arxiv.org/abs/2612.04795)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10b9c18203e7b2b4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_metast_poly_rr.py`](src/verify_metast_poly_rr.py), [`lean/MetastPolyRr.lean`](lean/MetastPolyRr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haiwen Dai, Kedar Hippalgaonkar ([arXiv:2612.04795](https://arxiv.org/abs/2612.04795), *A reaction-rate criterion for the retention of metastable inorganic polymorphs*) study A reaction-rate criterion for the retention of metastable inorganic polymorphs.

## Our Verified Contribution

1. **Universal Kinetic-Trapping Margin proving quench rate `kDec < kQuench` exceeding polymorph transformation rate leaves strictly positive kinetic retention margin `1 <= kQuench - kDec` with exact rate balance `kDec + (kQuench - kDec) = kQuench`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Metastable Inorganic Polymorph Kinetic-Retention Rate Criterion) (Python `0/0/0`, `10b9c18203e7b2b4`):** exact-Q/integer verification.
