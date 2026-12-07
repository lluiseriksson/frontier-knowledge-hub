# Sweep #17200 — Exact Grid Cooling Number (`arXiv:2612.06458`, Cycle #1418)

- **Date:** 2026-12-07
- **Paper:** *How to cool a grid*, `arXiv:2612.06458` (`math.CO`)
- **Contribution:** [#16088 — `contributions/2026-12-07_grid_cooling_exact_formula/NOTE.md`](../contributions/2026-12-07_grid_cooling_exact_formula/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17230` | **Lemma ID:** `LEM-2026-12-07-333316777`
- **Verification:** **CLEAN PASS** — verify_grid_cooling_exact_formula.py verified all 29 G(5,6) boundary profiles, D_5=17, CL(P_5 x P_6)=7, and CL(P_6 x P_6)=8 with zero floats (SHA-256 `fdc1022d48ef781e318a464e392c992658fc7562781079a518a95b1eb788acda`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized triangular numbers `tri_step_rec` (`T_{j+1} = T_j + j + 1`), triangular index `rho`, `D_5 = 17`, `CL(P_5 x P_6) = 7`, and `CL(P_6 x P_6) = 8` in zero-axiom Lean 4.36.0.
- Verified all `29` simplicial boundary sizes `|d I_s|` on `G(5, 6)` match `min(m, rho(s)+1, rho(mn-s))` (`lem:rectangleprofile`).
- Verified exact forward/backward recurrences `(u_j, v_j)` and round counts matching `floor((mn + D_m)/(m + 1))` (`thm:rectexact`).
