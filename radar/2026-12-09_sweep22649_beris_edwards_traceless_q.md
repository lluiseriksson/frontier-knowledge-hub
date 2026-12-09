# Sweep #22649 — Global well-posedness and eigenvalue preservation for the initial-boundary value problem of the co-rotational Beris-Edwards system with sixth-order potential in dimension two (`arXiv:2612.10798`, Cycle #2417)

- **Date:** 2026-12-09
- **Paper:** *Global well-posedness and eigenvalue preservation for the initial-boundary value problem of the co-rotational Beris-Edwards system with sixth-order potential in dimension two*, `arXiv:2612.10798` (`2D Co-Rotational Beris-Edwards Sixth-Order Q-Tensor PDEs (math.AP)`)
- **Contribution:** [#20543 — `contributions/2026-12-09_beris_edwards_traceless_q/NOTE.md`](../contributions/2026-12-09_beris_edwards_traceless_q/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22239` | **Verifier SHA-256:** `2cc1bfd90f29a5e9324927c1414a95256cb1a468d8c66c4c2160fa0b7aec2205`
- **Verification:** **CLEAN PASS** — `python -W error verify_beris_edwards_traceless_q.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BerisEdwardsTracelessQ.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q traceless Q-tensor deviator closure, co-rotational [W, Q] energy balance, and sixth-order bulk potential coercivity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including frobSq2x2_traceless, corot_skew_energy_orthog, and tr_q2_pos_of_nonzero (ALL_ZERO_BAD)
