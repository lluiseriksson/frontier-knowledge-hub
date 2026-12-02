# Optimal Inventory Trading Under Exogenous Interventions: Constructive Lean 4 Proofs of prop:interval-feas & thm:struc Clamping Feasibility + Exact DP Audit

- **Original Paper:** Frédéric Meunier & Rose Sossou Edou, [arXiv:2612.02195](https://arxiv.org/abs/2612.02195)
- **Date (UTC):** 2026-12-02T22:32:01Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f146b8fe63498e38`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_inventory_trading_feas.py`](src/verify_inventory_trading_feas.py), [`lean/InventoryTradingFeas.lean`](lean/InventoryTradingFeas.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Frédéric Meunier and Rose Sossou Edou ([arXiv:2612.02195](https://arxiv.org/abs/2612.02195), *Optimal inventory trading under exogenous random interventions*) prove Proposition `prop:interval-feas` (exact backward interval recursion `[a_t, b_t]` & shock-width condition `r_t^right - r_t^left <= b_{t+1} - a_{t+1}` characterizing feasible inventories) and Theorem `thm:struc` (optimality and feasibility of the clamped threshold policy `x_t^* = clamp(f_t, ell_t, u_t) - s_{t-1}`).

## Our Verified Contribution

1. **Constructive Proof of `prop:interval-feas` & `thm:struc` Clamping Feasibility (Lean 4):** Proves the exact one-step equivalence `ellZ <= uZ <=> (backA <= s <= backB ∧ rR - rL <= bNext - aNext)` for all `s in [0, S], C >= 0`, proves worst-case admissibility (`|x| <= C` and `s + x + r in [aNext, bNext]` for ALL `r in [rL, rR]`), proves unconditional feasibility of the clamped threshold policy `iClamp f ellZ uZ` for ANY threshold `f : Int`, and gives a zero-axiom 4-period backward-feasibility certificate.
2. **Exact Multi-Period Robust Reachability & DP Optimality Audit (Python `0/0/0`):** Verifies 100% agreement between `prop:interval-feas` and brute-force backward reachability across `48` 4-period instances, verifies discrete convexity (`lem:convex`) of `J_t`, and confirms the clamped policy achieves exact DP optimality across all `88` `(t, s, P)` state-price pairs.
