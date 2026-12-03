# Sweep #563 — Exotic Hyperbolic Groups & Kaplansky Conjectures: Zero-Axiom Lean 4 Direct-Finiteness / Idempotent / Zero-Divisor Implication Chain & 2x2 Matrix DF (`arXiv:2612.02155`)

- **Date (UTC):** 2026-12-03T02:44:32Z
- **Original author(s):** Winston Lee & Alexei Miasnikov ([arXiv:2612.02155](https://arxiv.org/abs/2612.02155))
- **Contribution:** `contributions/2026-12-03_kaplansky-direct-finiteness-idempotent-zero-divisor-chain-lean` (#547)
- **Verification:** Python `0/0/0` (`0c882d213047c204`), Lean 4.36.0 `3/3` (`2` axiom-free `[]`, `0 Classical.choice`)
- **Key verified results:**
  - **Zero-Axiom Kaplansky Implication Chain & `M_2(ℤ)` DF (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves `¬DF → nontrivial idempotent ∧ two-sided ZD` (`e = 1 - ba`), `NoZD → TrivialIdem ∧ DF`, and `M_2(ℤ)` direct finiteness.
  - **615-Check `M_2(F_p)` & Shift-Operator Audit (`0/0/0`):** verifies 534 `M_2(F_p)` invertible matrices, shift non-DF witnesses, and `F_p` domains.
