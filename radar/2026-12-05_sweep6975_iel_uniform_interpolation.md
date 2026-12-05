# Sweep #6975 — Failure of Uniform Interpolation in Intuitionistic Epistemic Logic (`arXiv:2611.38896`, Cycle #503)

- **Date:** 2026-12-05
- **Paper:** *The Failure of the Uniform Interpolation Property of Intuitionistic Epistemic Logic IEL*, `arXiv:2611.38896` (`math.LO / cs.LO`)
- **Contribution:** [#6714 — `contributions/2026-12-05_iel_uniform_interpolation/NOTE.md`](../contributions/2026-12-05_iel_uniform_interpolation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-7000` | **Lemma ID:** `LEM-2026-12-05-333315863`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice, 0 Quot.sound) (SHA-256 `8eddce905efe18b13dc6deef1a6e10f7319fa4f6032a928f376a5cc52c15a36b`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 299 exact checks covering 55 finite IEL Kripke chain countermodels validating all IPC/K/co-reflection/weak-factivity axioms and separating both Lemma 6.1 and Lemma 6.2 chains, plus 189 R_Box exponent invariants.
Formalized the complete cut-free Krupski-Yatmanov sequent calculus G in Lean 4.36.0 using permutation-free BoxSplit (R_Box) + (U) rules.
Proved FULL Lemma 5.1 (t15_lem5_1_no_boxPow_bot), FULL Lemma 5.2 (t16_lem5_2_no_boxPow_q), and strict separation (t19_cor_strict_box_iteration) across 20 constructive zero-axiom Lean theorems (9,020 total).
