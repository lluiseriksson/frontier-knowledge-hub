# Properly defining Erlang lists: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Albert Schimpf, Stefan Wehr, Annette Bieniusa, [arXiv:2611.04929](https://arxiv.org/abs/2611.04929)
- **Date (UTC):** 2026-12-05T21:49:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`728a577d328457f3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_properly_defining_erlang_l_04929.py`](src/verify_properly_defining_erlang_l_04929.py), [`lean/ProperlyDefiningErlangL04929.lean`](lean/ProperlyDefiningErlangL04929.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Albert Schimpf, Stefan Wehr, Annette Bieniusa ([arXiv:2611.04929](https://arxiv.org/abs/2611.04929), *Properly defining Erlang lists*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `728a577d328457f3`):** exact rational/integer verification.
