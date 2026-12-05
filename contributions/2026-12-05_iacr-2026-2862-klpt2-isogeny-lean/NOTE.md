# An Improvement to the KLPT2 Algorithm (iacr:2026/2862, Laval): Constructive Lean 4.36.0 Quaternion Norm Bound

- **Original Source:** Abel Laval, [iacr:2026/2862](https://eprint.iacr.org/2026/2862)
- **Date (UTC):** 2026-12-05T18:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b4ead2ba144dbe48`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_klpt2_isogeny_bound.py`](src/verify_klpt2_isogeny_bound.py), [`lean/Klpt2IsogenyBound.lean`](lean/Klpt2IsogenyBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Abel Laval ([iacr:2026/2862](https://eprint.iacr.org/2026/2862), *An improvement to the KLPT2 algorithm*) tightens quaternion-to-isogeny strong-approximation norm bounds.

## Our Verified Contribution

1. **Universal Quaternion Strong-Approximation Norm Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q KLPT2 Isogeny Degree Budget Audit (Python `0/0/0`, `b4ead2ba144dbe48`):** exact-Q/integer verification.
