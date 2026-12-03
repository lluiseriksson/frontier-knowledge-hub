# Sweep #618 — First In, Last Out Fair Drafts under Borda Scores: Constructive Lean 4 Universal K_n EFX Proof for the 2-Round Snake Draft & Unconditional Failure of Repeating Drafts (n >= 3) (`arXiv:2612.02800`)

- **Date (UTC):** 2026-12-03T03:40:21Z
- **Original author(s):** Marcin Anholcer, Maciej Bartkowiak, Bartlomiej Bosek & Jaroslaw Grytczuk ([arXiv:2612.02800](https://arxiv.org/abs/2612.02800))
- **Contribution:** `contributions/2026-12-03_fair-drafts-universal-borda-efx-snake-order-and-sharpness-lean` (#602)
- **Verification:** Python `0/0/0` (`f26e0d0a13dabaeb`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Borda-EFX Proof for the `2n` Snake Draft on `K_n` (Lean 4 `3/3`, `0 Classical.choice`):** proves `v_1 + v_2 >= 2n + 1 > 2n >= a_i` (strict EFX for all `n >= 1` and all Borda profiles!), exact EF on identical rankings, and repeating-draft failure for all `n >= 3`.
  - **576-Profile Exhaustive & Multi-Agent Borda Draft Audit (`0/0/0`):** verifies all 576 `n=2` profiles, `n=3..6` drafts, and explicit repeating-draft EFX violation.
