# Sweep #6073 — Local Ground-State Stability Under Distant Perturbations & Weak Errors (`arXiv:2612.06286`, Cycle #443)

- **Date:** 2026-12-05
- **Paper:** *Local ground-state stability under distant perturbations and weak errors in long-range quantum systems*, `arXiv:2612.06286` (`quant-ph`)
- **Contribution:** [#5897 — `contributions/2026-12-05_long_range_ground_state_stability/NOTE.md`](../contributions/2026-12-05_long_range_ground_state_stability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6098` | **Lemma ID:** `LEM-2026-12-05-333315803`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `e240913d32730cc7e3ba9247584cbafd8c1c4252b65c91930122e5510528a79b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Certified exact Theorem I-III weak-error exponent hierarchy across D=1..3, plus 4x4/8x8 XXZ exchange positivity, [k_12, k_23] != 0, and level-crossing bracket M_c in [Delta, M_tr].
Verified 8x8 cyclic-permutation soft-gap circuit (min(Delta, J_i) = 1/25 -> 0), Pythagorean frustrated dimers (E = -1/4, gap = 1/2 at t = 3/4), and anchored impurity counterexample without tail decay (b_R = 3/8 -> ground energy -9/8, trace dist = 2).
Certified single-spin Bloch sharpness (trace-norm squared 2/5, mag loss 1/5 at Delta=4, b=3/2) and box distance bounds [R, (D+1)*R] + 20 zero-axiom Lean 4.36.0 theorems.
