# Sweep #521 — Finiteness of Shallow Logical Operators & Sharp Depth Threshold 2*ceil(log_rho d)-1: Constructive Lean 4 Lightcone Bound & Zero-Axiom rho-ary Parity-Tree Synthesis (`arXiv:2612.02000`)

- **Date (UTC):** 2026-12-03T01:47:27Z
- **Original author(s):** Yimin Lu ([arXiv:2612.02000](https://arxiv.org/abs/2612.02000))
- **Contribution:** `contributions/2026-12-03_shallow-logical-operators-sharp-depth-threshold-and-parity-tree-lean` (#505)
- **Verification:** Python `0/0/0` (`71524212debab681`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Lightcone-Split Bound & Zero-Axiom Parity-Tree Conjugation (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `ρ^(min(t, h+1-t)) < d` for all `h < 2m-1`, exact `m-1` compression to `<= ρ` qubits, and exact CNOT fan-in/fan-out parity-tree uncomputation with `[]` axioms.
  - **30,418-Check Lightcone & Circuit Audit (`0/0/0`):** verifies `28,455` subcritical cones, `995` critical depths, and `968` exact `F_2` parity-tree simulations.
