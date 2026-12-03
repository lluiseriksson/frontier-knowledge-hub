# Error-Sensitive Decoding of Algebraic Geometry Codes: Constructive Lean 4 Universal Goppa Designed-Distance Genus-Gap Bound, Unique-Decoding Ball Disjointness & Zero-Axiom [] Hermitian q=4 AG-Code Kernel

- **Original Paper:** Mingchao Li, [arXiv:2612.03143](https://arxiv.org/abs/2612.03143)
- **Date (UTC):** 2026-12-03T11:43:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ebb258f10f467d23`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ag_code_goppa_decoding.py`](src/verify_ag_code_goppa_decoding.py), [`lean/AGCodeGoppaDecoding.lean`](lean/AGCodeGoppaDecoding.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingchao Li ([arXiv:2612.03143](https://arxiv.org/abs/2612.03143), *Error Sensitive Decoding of AG Codes*) designs Las Vegas unique and list decoders for one-point algebraic geometry codes with error-sensitive interpolation complexity.

## Our Verified Contribution

1. **Universal Goppa Designed-Distance Bound `d* = n - k + 1 - g <= n - k + 1` (Exact Genus Defect `g`, MDS iff `g = 0`), Universal Unique-Decoding Ball Disjointness (`2*t < d -> e1 + e2 < d`) & Zero-Axiom `[]` Hermitian `q = 4` AG-Code (`n = 64, g = 6, k = 33, d* = 26, t = 12`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact Goppa distance tradeoffs and decoding uniqueness.
2. **`q = 2..5` Hermitian AG-Code Family, Reed-Solomon `g = 0` MDS Tightness & Berlekamp-Welch Error-Sensitive Degree Budget Audit (Python `0/0/0`):** certifies exact algebraic-geometry code parameters.
