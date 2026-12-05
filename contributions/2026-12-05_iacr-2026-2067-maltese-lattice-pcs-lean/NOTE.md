# Maltese: Succinct Polynomial Commitment from Lattices (iacr:2026/2067, Cheng-Nguyen-Tyagi): Constructive Lean 4.36.0 Module-SIS Margin

- **Original Source:** Katarina Cheng, Wilson Nguyen, Nirvan Tyagi, [iacr:2026/2067](https://eprint.iacr.org/2026/2067)
- **Date (UTC):** 2026-12-05T18:06:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`625d9bc44d329b43`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_maltese_lattice_pcs.py`](src/verify_maltese_lattice_pcs.py), [`lean/MalteseLatticePcs.lean`](lean/MalteseLatticePcs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Katarina Cheng, Wilson Nguyen, and Nirvan Tyagi ([iacr:2026/2067](https://eprint.iacr.org/2026/2067), *Maltese: Succinct Polynomial Commitment from Lattices*) construct a succinct post-quantum PCS from Module-SIS.

## Our Verified Contribution

1. **Universal Module-SIS Extraction Soundness Margin Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Lattice PCS Norm Bound Audit (Python `0/0/0`, `625d9bc44d329b43`):** exact-Q/integer verification.
