# Sweep #470 — Optimal Inventory Trading Under Exogenous Interventions: Constructive Lean 4 Proofs of prop:interval-feas & thm:struc Clamping Feasibility + Exact DP Audit (`arXiv:2612.02195`)

- **Date (UTC):** 2026-12-02T22:32:01Z
- **Original author(s):** Frédéric Meunier & Rose Sossou Edou ([arXiv:2612.02195](https://arxiv.org/abs/2612.02195))
- **Contribution:** `contributions/2026-12-02_inventory-trading-exogenous-interventions-interval-feas-and-clamping-lean` (#453)
- **Verification:** Python `0/0/0` (`f146b8fe63498e38`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Constructive Proofs of `prop:interval-feas` & `thm:struc` Feasibility (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves the exact backward interval feasibility iff characterization, robust worst-case admissibility across `[rL, rR]`, unconditional feasibility of the clamped threshold policy `thm:struc`, and a zero-axiom 4-period cert.
  - **48-Instance Brute-Force Reachability & Exact Convex DP Audit (`0/0/0`):** matches `prop:interval-feas` against brute-force robust reachability on all `48` instances and confirms exact DP optimality & `lem:convex` across `88` `(t, s, P)` clamping evaluations.
