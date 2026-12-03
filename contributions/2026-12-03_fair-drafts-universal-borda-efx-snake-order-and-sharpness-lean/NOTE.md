# First In, Last Out Fair Drafts under Borda Scores: Constructive Lean 4 Universal K_n EFX Proof for the 2-Round Snake Draft & Unconditional Failure of Repeating Drafts (n >= 3)

- **Original Paper:** Marcin Anholcer, Maciej Bartkowiak, Bartlomiej Bosek & Jaroslaw Grytczuk, [arXiv:2612.02800](https://arxiv.org/abs/2612.02800)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f26e0d0a13dabaeb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_snake_draft_efx_borda.py`](src/verify_snake_draft_efx_borda.py), [`lean/SnakeDraftEfxBorda.lean`](lean/SnakeDraftEfxBorda.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marcin Anholcer, Maciej Bartkowiak, Bartlomiej Bosek, and Jaroslaw Grytczuk ([arXiv:2612.02800](https://arxiv.org/abs/2612.02800), *First in, last out: fair drafts along a line and in the long run*) study universal picking orders guaranteeing envy-freeness up to any item (EFX) under sincere Borda valuations `m, m-1, ..., 1` along edges of an agent graph `G`, where universal orders on complete graphs `K_n` have length at most `2n`.

## Our Verified Contribution

1. **Complete Constructive Proof of Universal `K_n` Borda-EFX for the `2n` Snake Draft & Repeating-Draft Failure (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively for EVERY `n >= 1`: (a) **universal Borda-EFX theorem on `K_n`**: in the 2-round snake draft `(1..n, n..1)`, sincere picking at turns `j` and `2n + 1 - j` guarantees `v_1 >= 2n + 1 - j` and `v_2 >= j`, hence total value `v_1 + v_2 >= 2n + 1`, which STRICTLY exceeds ANY single item's Borda score (`<= 2n`) left after dropping either item from ANY rival's bundle; (b) exact strict Envy-Freeness (EF, every agent gets `2n + 1`) under identical Borda scores; and (c) exact necessity of reversal: the non-reversed repeating draft `(1..n, 1..n)` unconditionally violates EFX for EVERY `n >= 3` (`(n + 1) + 1 = n + 2 < 2n`)!
2. **576-Profile Exhaustive `n = 2` & Multi-Agent `n = 3..6` Draft Audit (Python `0/0/0`):** Exhaustively simulates ALL `24 x 24 = 576` Borda preference profiles for `n = 2`, diverse profiles for `n = 3..6`, and verifies the exact `n = 3` non-reversed EFX counterexample.
