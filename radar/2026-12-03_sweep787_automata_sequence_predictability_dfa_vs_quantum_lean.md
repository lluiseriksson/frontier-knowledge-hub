# Sweep #787 — Probabilistic, Quantum & Counter Automata Cannot Beat DFA Sequence Prediction: Constructive Lean 4 Affine Optimality, Bloch POVM Bound & Zero-Axiom [] DFA Kernel (`arXiv:2612.03834`)

- **Date (UTC):** 2026-12-03T08:16:19Z
- **Original author(s):** Santiago Cifuentes, Santiago Figueira, Ariel Bendersky & Martin Moron ([arXiv:2612.03834](https://arxiv.org/abs/2612.03834))
- **Contribution:** `contributions/2026-12-03_automata-sequence-predictability-dfa-vs-quantum-lean` (#759)
- **Verification:** Python `0/0/0` (`f024c865270c8a19`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Affine Optimality & Bloch-POVM Bound (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that probabilistic and qubit POVM predictors cannot beat deterministic `min(c0, c1)`.
  - **6561-Pair Bloch-Disk POVM & 4-State DFA Audit (`0/0/0`):** certifies `Tr(rho M_1) in [0,1]` and exact DFA error optimality.
