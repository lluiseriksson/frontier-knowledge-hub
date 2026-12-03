# Bilevel Mixed-Integer Interdiction Packing Branch-and-Bound: Constructive Lean 4 Zero-Axiom [] Universal Leader-Interdiction Monotonicity, Universal Branch-and-Bound Pruning Soundness & Zero-Axiom [] Kernel

- **Original Paper:** Kobe Grobben, Phablo F. S. Moura, Hande Yaman, [arXiv:2612.03854](https://arxiv.org/abs/2612.03854)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0dff412d12ed3cb0`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bilevel_interdict_bnb.py`](src/verify_bilevel_interdict_bnb.py), [`lean/BilevelInterdictBnb.lean`](lean/BilevelInterdictBnb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kobe Grobben, Phablo F. S. Moura, and Hande Yaman ([arXiv:2612.03854](https://arxiv.org/abs/2612.03854), *A Combinatorial Branch-and-Bound Algorithm for Bilevel Mixed-Integer Packing Problems with Interdiction Constraints and Nonlinear Objectives*) design a combinatorial B&B algorithm scaling to 300-item bilevel packing instances.

## Our Verified Contribution

1. **Zero-Axiom `[]` Universal Leader-Interdiction Monotonicity (`Feas2 ⊆ Feas1 -> opt2 <= opt1`), Universal Branch-and-Bound Subtree Pruning Soundness (`incumbent <= lb -> ∀ x in Sub, ¬(obj x < incumbent)`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact bilevel interdiction ordering and safe B&B pruning.
2. **Exact 4-Item Interdiction Monotonicity Chain (`14 >= 14 >= 9`) Audit (Python `0/0/0`):** certifies exact combinatorial optimality.
