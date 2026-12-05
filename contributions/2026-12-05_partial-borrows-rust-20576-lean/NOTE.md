# Partial Borrows in Rust: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Sasha Pak, Richard Willie, Umang Mathur et al., [arXiv:2611.20576](https://arxiv.org/abs/2611.20576)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bff231ce4ac78e76`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_partial_borrows_rust_20576.py`](src/verify_partial_borrows_rust_20576.py), [`lean/PartialBorrowsRust20576.lean`](lean/PartialBorrowsRust20576.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sasha Pak, Richard Willie, Umang Mathur et al. ([arXiv:2611.20576](https://arxiv.org/abs/2611.20576), *Partial Borrows in Rust*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `bff231ce4ac78e76`):** exact rational/integer verification.
