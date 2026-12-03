# Stembridge's Monomial Characters Conjecture for Two-Row Partitions: Zero-Axiom [] Lean 4 (1 + s_i) Generator Algebra, Two-Row Ballot Dimension & S_n Positivity Audit

- **Original Paper:** Adhitya Mangudy Venkata Ganesh & Son Nguyen, [arXiv:2612.02797](https://arxiv.org/abs/2612.02797)
- **Date (UTC):** 2026-12-03T03:40:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74b58f50b4b27e10`), Lean 4.36.0 `3/3` (`2` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_stembridge_two_row_characters.py`](src/verify_stembridge_two_row_characters.py), [`lean/StembridgeTwoRowCharacters.lean`](lean/StembridgeTwoRowCharacters.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adhitya Mangudy Venkata Ganesh and Son Nguyen ([arXiv:2612.02797](https://arxiv.org/abs/2612.02797), *Stembridge's Monomial Characters Conjecture for Two-Row Partitions*) reduce Stembridge's positivity conjecture to products of `(1 + s_i)` in `C[S_n]` and prove it for all two-row partitions `(n - k, k)`.

## Our Verified Contribution

1. **Zero-Axiom `[]` `(1 + s_i)` Generator Algebra & Exact Two-Row Ballot Dimension Formula (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** idempotent scaling `(1 + s)^2 = (1 + s) + (1 + s)` for any involution `s^2 = 1`; (b) **ZERO-AXIOM `[]`** disjoint commutation `(1 + s)(1 + t) = (1 + t)(1 + s)` whenever `s t = t s`; and (c) **exact two-row irreducible character dimension ballot formula** `(n - k + 1)*(C(n, k) - C(n, k - 1)) = (n - 2k + 1)*C(n, k)` for ALL `1 <= k`, `2k <= n`.
2. **Exact `Z[S_n]` `(1 + s_i)` Group-Algebra & Two-Row Character Positivity Audit (Python `0/0/0`):** Verifies `19` group-algebra identities (including the exact Hecke-like braid cubic `g_i g_{i+1} g_i - g_i = g_{i+1} g_i g_{i+1} - g_{i+1}`) and `96` exact character evaluations of both induced `phi^{(n-k, k)}` and irreducible `chi^{(n-k, k)}` on `(1 + s_i)` products in `S_3, S_4, S_5`.
