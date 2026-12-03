# Reflexivity Criteria and Minimality in Subtraction Games: Zero-Axiom [] Lean 4 Maki Minimality Principle, All-k 1-Pile Reflexivity & Classical 2-Pile Nim Reflexivity

- **Original Paper:** Takuto Maki, [arXiv:2612.03458](https://arxiv.org/abs/2612.03458)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`20d7538bad89646f`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_subtraction_game_reflexivity.py`](src/verify_subtraction_game_reflexivity.py), [`lean/SubtractionGameReflexivity.lean`](lean/SubtractionGameReflexivity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takuto Maki ([arXiv:2612.03458](https://arxiv.org/abs/2612.03458), *Reflexivity criteria and minimality in subtraction games*) introduces a new criterion for reflexivity `(S*)* = S` of subtraction games (where `S*` is the set of nonzero `P`-positions), recovers Larsson's criterion, and proves that every reflexive subtraction set is minimal among all subtraction sets with the same `P`-positions.

## Our Verified Contribution

1. **Zero-Axiom `[]` Maki Minimality Principle, All-`k` 1-Pile Reflexivity & Classical 2-Pile Nim Reflexivity (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** abstract Maki minimality theorem: if every `s in S` is an `N`-position whose unique `S`-move into `P` lands at `0`, then ANY subset `T subseteq S` generating the same `P`-positions satisfies `S subseteq T` (`T = S`); (b) exact all-`k >= 1` reflexivity of 1-pile subtraction games `S_k = {1, ..., k}` (`P(S_k) = {(k + 1)*m}`, `P(S_k*) = {0..k}`, so `(S_k*)* = S_k`); and (c) exact reflexivity of Classical 2-pile Nim `S_Nim` (`P(S_Nim) = {(m, m)}`, `(S_Nim*)* = S_Nim`).
2. **Exact 1D & 2D Subtraction-Game `P`-Position, Dual `(S*)*` & Minimality Audit (Python `0/0/0`):** Computes exact `P(S)` and `(S*)*` for `S_1..S_6` (`[0..60]`), Classical 2-pile Nim (`[0..12]^2`), and the non-reflexive non-minimal counterexample `{1, 2, 4}` (`(S*)* = {1, 2} != {1, 2, 4}`).
