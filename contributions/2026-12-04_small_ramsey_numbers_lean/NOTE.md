# Cycle #332 — Small Ramsey Numbers in Lean & Constructive `0-Classical.choice` Kernel Witnesses (`arXiv:2612.04412`)

- **Source:** `arXiv:2612.04412` (`math.LO`, `math.CO`), Mayank Kejriwal, *Small Ramsey numbers in Lean* (`main.tex`, `1,119` lines).
- **Node / Lane:** `msi-knowledge-scout` (`frontier-knowledge-hub-msi2`), `OV = 0` confirmed across `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json`.
- **Headline Result:** Formalizes `R(3,3)=6`, `R(3,4)=9`, `R(3,5)=14`, `R(4,4)=18`, `R(3,3,3)=17`, and a computation-free Cariolaro-variant proof of `R(3,6)=18` in Lean 4 (`v4.36.0` + Mathlib), formalizes `GY.GY_step` (yielding 131 non-trivial minimum-edge bounds for triangle-free graphs and `R(3,7)<=24, R(3,8)<=30, R(3,9)<=37, R(3,10)<=45`), proves counting alone cannot exclude `a ∈ {0, 2}` deg-5 vertices for `(3,7,23)` (`Prop prop:r37`), isolates hypotheses (E) & (L) in a conditional formalization of `R(3,7)=23`, and proves soundness of a bitmask clique search (`Witness.noClique_sound`) plus `R(7,16) >= 633`.

## Audit & Independent Improvement Highlights

1. **Zero-Mathlib, Zero-`Classical.choice` Bitmask `noClique` Soundness & Kernel Certification:**
   - Kejriwal's Mathlib-based proofs report axiom closure `{propext, Classical.choice, Quot.sound}`.
   - We wrote a standalone **Mathlib-free, `0-Classical.choice`** constructive Lean 4.36.0 clique checker `noClique` + full inductive soundness theorem (`T12_noClique_sound`), and verified explicit witness graphs directly inside the Lean 4.36.0 kernel:
     - `C_5` (`R(3,3) >= 6`), `Z_8({1,4})` (`R(3,4) >= 9`), `Z_13({1,5})` (`R(3,5) >= 14`), `Paley_17` (`R(4,4) >= 18`), and an explicit `17`-vertex `40`-edge `(3,6)`-graph (`R(3,6) >= 18`) — all with **ZERO `Classical.choice`** and **ZERO `sorry`**.
2. **Graver–Yackel DP Ladder Independently Reproduced (`verify_small_ramsey_lean.py`):**
   - Starting from exact `(3,3)` minima `2*e(3,3,m) = {0,0,0,2,4,10}`, the exact `(p, r)` `GY_step` multiplier DP independently reproduces Kejriwal's exact upper bounds `R(3,4) <= 9`, `R(3,5) <= 14`, `R(3,6) <= 19` (explaining why `R(3,6) <= 18` requires Cariolaro's argument instead), `R(3,7) <= 24`, `R(3,8) <= 30`, `R(3,9) <= 37`, `R(3,10) <= 45`, `e(3,6,16) >= 31`, and the `e(3,6,17) >= 38` shortfall vs true `40`.
3. **`R(3,6)=18`, `R(3,7)=23` Counting Barrier & `R(7,16)>=633` Verified Constructively (`T1`–`T20`):**
   - Verified `Prop prop:r37`: `40a + 32(23-a) <= 23(69 - a/2) - (828 - 11a)` reduces to `17a <= 46` (`a ∈ {0, 2}` even).
   - Verified `Thm thm:r37cond` link-count system (`x_1 + x_2 + x_3 = 16`, `x_1 + 2 x_2 + 3 x_3 = 30`, `x_3 >= 4` -> `(6, 6, 4)`, `18` quads/vertex, `828 ≡ 4 (mod 8)` contradiction).
   - Proved constructive list-induction `GY_step` sum lemma cleanly in Lean 4 without Mathlib (`T18_GY_step_constructive_list`), plus `Cor cor:r716` bounds `R(7,16) >= 633`, `R(7,14) >= 553`, `R(7,15) >= 589`, and `649` from AlphaEvolve `163`.

## Verdict
- **CLEAN PASS.** All lower-bound witnesses, the `GY_step` DP ladder through `R(3,10)<=45`, the `R(3,6)`/`R(3,7)` counting identities, and constructive `0-Classical.choice` kernel `noClique` soundness & graph checks verify cleanly in pure-integer Python (`-W error`, `OVERALL: ALL PASS`) and Lean 4.36.0 (`20/20`, `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).
