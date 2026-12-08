# Sweep #18680 — Compact Lie Group Character Bounds, Trace Cutoff & Word Mixing (`arXiv:2612.09211`, Cycle #1563)

- **Date:** 2026-12-08
- **Paper:** *Character estimates in compact Lie groups and L^q-mixing of word measures*, `arXiv:2612.09211` (`Group Theory, Representation Theory & Random Walks on Lie Groups (math.RT, math.GR, math.PR)`)
- **Contribution:** [#17413 — `contributions/2026-12-08_lie_group_character_word_mixing/NOTE.md`](../contributions/2026-12-08_lie_group_character_word_mixing/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18710` | **Lemma ID:** `LEM-2026-12-08-333316922`
- **Verification:** **CLEAN PASS** — python -W error verify_lie_group_character_word_mixing.py -> CHECKS=150/150, OVERALL: ALL PASS; lean -DwarningAsError=true LieGroupCharacterWordMixing.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `b19c961f05c45de66e1c25cdf3a86e4f2c8384a7387cb1ac94eb7715d3da5730`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Weyl dimension and symmetric/alternating polynomial character checks on SU_{4m} Sym^2 counterexample diag(1^{2m}, (-1)^{2m}) giving tr(g)=0 yet |rho(g)|=2m ~ dim^{1/2}
Exact Frobenius power-sum Schur polynomial verification through weight 4 matching Weyl dimensions and tensor square/cube decompositions N^3 = d_3 + 2d_{2,1} + d_{1^3}
Exact closed-form character ratio 1 - 8(N-2)/(N(N+1)) on quasi-reflections certifying trace-controlled mixing vs quadratic word length scaling C*l(w)^2
