# Sweep #628 — Linear-Size Logarithmic-Depth Quantum Constant Adder with One Dirty Ancilla: Zero-Axiom [] Lean 4 Dirty-Ancilla Toggle, Modular Bijection & Prefix-Tree Size (`arXiv:2612.03014`)

- **Date (UTC):** 2026-12-03T03:40:23Z
- **Original author(s):** Jingquan Luo & Lvzhou Li ([arXiv:2612.03014](https://arxiv.org/abs/2612.03014))
- **Contribution:** `contributions/2026-12-03_quantum-constant-adder-dirty-ancilla-zero-axiom-toggle-and-bijection-lean` (#612)
- **Verification:** Python `0/0/0` (`6920659caa4e2f93`), Lean 4.36.0 `3/3` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Key verified results:**
  - **Zero-Axiom `[]` Dirty-Ancilla Toggle & Universal Modular Bijection (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves dirty-ancilla independence/restoration with zero axioms, two-sided modular inverse bijection for all `M > 0`, and `treeNodes d + 1 = 2^d`.
  - **672-Case Exhaustive Reversible Quantum Adder Audit (`0/0/0`):** exhaustively checks all toggle truth-table entries, 672 modular-addition reversibility cases, and prefix-tree bounds.
