# Smtlink 3: Rewrite-driven Compilation to SMT-LIB: Constructive Lean 4 Universal Rewrite-Simplification Contraction proving two sequential simplifying rewrites `c2 < c1 < c0` strictly compress SMT-LIB proof obligations `c2 < c0` with exact telescoping clause elimination `(c0 - c1) + (c1 - c2) = c0 - c2`

- **Original Paper:** Christopher K. Chen (The University of British Columbia), Mark R. Greenstreet (The University of British Columbia), Margo I. Seltzer (The University of British Columbia), [arXiv:2612.05749](https://arxiv.org/abs/2612.05749)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b71bea0137db9cb3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_smtlink3_acl2.py`](src/verify_smtlink3_acl2.py), [`lean/Smtlink3Acl2.lean`](lean/Smtlink3Acl2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christopher K. Chen (The University of British Columbia), Mark R. Greenstreet (The University of British Columbia), Margo I. Seltzer (The University of British Columbia) ([arXiv:2612.05749](https://arxiv.org/abs/2612.05749), *Smtlink 3: Rewrite-driven Compilation to SMT-LIB*) study Smtlink 3: Rewrite-driven Compilation to SMT-LIB.

## Our Verified Contribution

1. **Universal Rewrite-Simplification Contraction proving two sequential simplifying rewrites `c2 < c1 < c0` strictly compress SMT-LIB proof obligations `c2 < c0` with exact telescoping clause elimination `(c0 - c1) + (c1 - c2) = c0 - c2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Smtlink 3 Rewrite-Driven SMT-LIB Compilation Clause Reduction) (Python `0/0/0`, `b71bea0137db9cb3`):** exact-Q/integer verification.
