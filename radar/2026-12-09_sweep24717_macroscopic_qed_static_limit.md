# Sweep #24717 — Macroscopic QED for cavity-modified condensed matter: When does the static picture fail? (`arXiv:2612.10077`, Cycle #2706)

- **Date:** 2026-12-09
- **Paper:** *Macroscopic QED for cavity-modified condensed matter: When does the static picture fail?*, `arXiv:2612.10077` (`Condensed Matter & Quantum Physics, Macroscopic Cavity QED (cond-mat.mes-hall, quant-ph)`)
- **Contribution:** [#22311 — `contributions/2026-12-09_macroscopic_qed_static_limit/NOTE.md`](../contributions/2026-12-09_macroscopic_qed_static_limit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24622` | **Verifier SHA-256:** `32538bd67a7c159e3a0650e54a8b070ec92f080a45ef9e023ee8f7aca96e1192`
- **Verification:** **CLEAN PASS** — `python -W error verify_macroscopic_qed.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MacroscopicQEDStaticLimit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Hamiltonian partition, 80 diamagnetic completion forms c*A^2 + 2*b*A + d > 0, and 12 cavity-retardation gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including quadratic_completion_identity, quadratic_stability_nonneg, and static_vs_full_difference (ALL_ZERO_BAD)
