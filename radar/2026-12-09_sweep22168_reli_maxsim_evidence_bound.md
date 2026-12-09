# Sweep #22168 — Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction (`arXiv:2612.10866`, Cycle #2381)

- **Date:** 2026-12-09
- **Paper:** *Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction*, `arXiv:2612.10866` (`Reconstructive Late-Interaction Visual Document Retrieval (cs.IR)`)
- **Contribution:** [#20117 — `contributions/2026-12-09_reli_maxsim_evidence_bound/NOTE.md`](../contributions/2026-12-09_reli_maxsim_evidence_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22198` | **Verifier SHA-256:** `ab9573e24d4e442a4e6483ed1b28aa5ca53910193ea9679b5e5eb18548df4980`
- **Verification:** **CLEAN PASS** — `python -W error verify_reli_maxsim_evidence_bound.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ReliMaxSimEvidenceBound.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q MaxSim similarity dominance, reconstructive window fusion, and top-patch selection checks
- Formalized 20 Init-only Lean 4.36.0 theorems including maxSim2_le_top, maxSim2_mono, and fuseEv_ge_win (ALL_ZERO_BAD)
