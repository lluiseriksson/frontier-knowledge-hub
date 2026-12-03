# Sweep #558 — Verifiable High-Dimensional Entanglement Witnesses: Constructive Lean 4 Dimension-Universal Swap Witness Separable Positivity & Antisymmetric Detection (`arXiv:2612.01217`)

- **Date (UTC):** 2026-12-03T02:44:31Z
- **Original author(s):** Yasmin Bougammoura & Martin Plavala ([arXiv:2612.01217](https://arxiv.org/abs/2612.01217))
- **Contribution:** `contributions/2026-12-03_bipartite-swap-entanglement-witness-separable-and-antisymmetric-lean` (#542)
- **Verification:** Python `0/0/0` (`1b975feb0c68489a`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Dimension-Universal Swap Entanglement Witness (Lean 4 `4/4`, `0 Classical.choice`):** proves `⟨u⊗v, S(u⊗v)⟩ = ⟨u,v⟩^2 >= 0`, separable convex positivity, `⟨A, SA⟩ = -‖A‖^2 <= 0`, and Werner dimension splits for all `d`.
  - **1,540-Check `d=2,3,4` Entanglement-Witness Audit (`0/0/0`):** verifies 768 product states, 768 antisymmetric states, and 4 Werner thresholds.
