# Blazing-Fast SMT-LIB Parsing for Rust and Lean: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Jan Onderka, Armin Biere, Henrik Böving, [arXiv:2611.00185](https://arxiv.org/abs/2611.00185)
- **Date (UTC):** 2026-12-05T21:49:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`19cc15fc93ed9cba`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_blazing_fast_smt_lib_00185.py`](src/verify_blazing_fast_smt_lib_00185.py), [`lean/BlazingFastSmtLib00185.lean`](lean/BlazingFastSmtLib00185.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jan Onderka, Armin Biere, Henrik Böving ([arXiv:2611.00185](https://arxiv.org/abs/2611.00185), *Blazing-Fast SMT-LIB Parsing for Rust and Lean*) present results in cs.LO.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `19cc15fc93ed9cba`):** exact rational/integer verification.
