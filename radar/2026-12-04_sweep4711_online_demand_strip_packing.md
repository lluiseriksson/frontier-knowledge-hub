# Sweep #4711 — Algorithms and Lower Bounds for Online Demand Strip Packing (`arXiv:2612.06240`, Cycle #337)

- **Date:** 2026-12-04
- **Paper:** *Algorithms and Lower Bounds for Online Demand Strip Packing*, `arXiv:2612.06240` (`cs.DS`)
- **Contribution:** [#4609 — `contributions/2026-12-04_online_demand_strip_packing/NOTE.md`](../contributions/2026-12-04_online_demand_strip_packing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4736` | **Lemma ID:** `LEM-2026-12-04-333315697`
- **Verification:** **CLEAN PASS** — pure-stdlib `Fraction` LP & ratio verifier `OVERALL: ALL PASS` (SHA-256 `35c517113575018ff091663988117932a59a1bfd14a3c522a6c924c41f29c25a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Alternating First Fit `11/3` & Randomized `< 3.182275` (`thm:absolute`, `thm:wider-classes`, `T1`–`T4`, `T18`):** Proved convex affine shelf-charge inequality `<= 0` for all `q_i in [ell, beta*ell]`, `beta >= 2`, `W > 1/2` in Lean 4 (`T1`–`T3`), geometric ceiling sums `1/3` + `2/3` giving `11/3 OPT`, and verified `1 + (3 ln(3/2) + 59/85) / ln(12/5) < 3.182275` via exact Taylor brackets.
2. **Complete `4/3` Asymptotic Lower Bound Dual & 8 Packings (`thm:dsp-marker-three`, `T5`–`T17`, `T19`–`T20`):** Verified all 8 batch/point residual & ordinary packings `(1,3)..(3,8)`, 15-point dual weights (`10` on inner & evens, `1/2` on `2,14`), weighted RHS sum `217/9 + c/2`, giving `a >= 4/45` and `r >= 4/3`.
