# Sweep #517 — General Fault Trees in Lean 4: Zero-Dependency Metatheory for Positive Monotonicity, De Morgan Dualization of k-of-n Gates & Exact Boundary Collapses (`arXiv:2612.02057`)

- **Date (UTC):** 2026-12-03T01:47:26Z
- **Original author(s):** Adnan Rashid ([arXiv:2612.02057](https://arxiv.org/abs/2612.02057))
- **Contribution:** `contributions/2026-12-03_general-fault-trees-positive-monotonicity-demorgan-kofn-lean` (#501)
- **Verification:** Python `0/0/0` (`a4d660f788f97b9f`), Lean 4.36.0 `3/3` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Zero-Dependency General Fault Tree Metatheory (Lean 4 `3/3`, `0 Classical.choice`, `2` axiom-free):** proves positive monotonicity & all 4 `k`-of-`n` boundary collapses with `[]` axioms, plus general `k`-of-`n` De Morgan dualization.
  - **2,816-Check Semantic & MCS-DNF Audit (`0/0/0`):** verifies `1,536` monotonicity, `512` MCS-DNF, and `768` De Morgan dual evaluations.
