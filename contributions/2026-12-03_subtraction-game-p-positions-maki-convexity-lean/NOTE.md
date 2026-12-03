# Extremal Subtraction Sets with Common P-Positions: Constructive Lean 4 ALL-3 ZERO-AXIOM [] Full-Generality Proofs of Maki Theorems (1) & (4) + Period-7 Kernel

- **Original Paper:** Takuto Maki, [arXiv:2612.03786](https://arxiv.org/abs/2612.03786)
- **Date (UTC):** 2026-12-03T08:16:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5565dd6210d82d11`), Lean 4.36.0 `3/3` (**ALL `3/3` AXIOM-FREE `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_subtraction_game_p_positions.py`](src/verify_subtraction_game_p_positions.py), [`lean/SubtractionGamePPositions.lean`](lean/SubtractionGamePPositions.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Takuto Maki ([arXiv:2612.03786](https://arxiv.org/abs/2612.03786), *Extremal elements of the family of subtraction sets with common `P`-positions in subtraction games*) characterizes the family `S(W)` of subtraction sets sharing `P`-position set `W`, establishing the canonical maximum element `S_max(W)` (Theorem 1) and interval convexity of `S(W)` (Theorem 4).

## Our Verified Contribution

1. **ALL-3 ZERO-AXIOM `[]` Full-Generality Formalization of Maki's Theorem (4) (Convexity) & Theorem (1) (Canonical Maximum `S_max(W)`) + Period-7 Kernel (Lean 4 `3/3`, ALL `3/3` ZERO AXIOMS `[]`, `0 Classical.choice`):** proves IN FULL GENERALITY for arbitrary `W, S1, T, S2 : Nat -> Prop` with **ZERO AXIOMS `[]`** that `S1 <= T <= S2` with `S1, S2 in S(W)` implies `T in S(W)`, proves `S_max(W)` contains every `S in S(W)`, and certifies period-7 `S_min <= S_mid <= S_max` up to `n=28`.
2. **Exhaustive Period-4 & Period-7 Convexity and Strict Maximality Audit (Python `0/0/0`):** tests every subset in the interval `[S7_min, S7_max cap [1..12]]` and confirms every forbidden difference in `W7 - W7` breaks `W7`.
