# Sweep #21666 — Néel-vector control of Majorana edge modes and transport in altermagnet-superconductor hybrids (`arXiv:2612.11006`, Cycle #2324)

- **Date:** 2026-12-09
- **Paper:** *Néel-vector control of Majorana edge modes and transport in altermagnet-superconductor hybrids*, `arXiv:2612.11006` (`Altermagnet-Superconductor Hybrids & Majorana Modes (cond-mat.mes-hall, cond-mat.supr-con)`)
- **Contribution:** [#19670 — `contributions/2026-12-09_altermagnet_majorana_gap/NOTE.md`](../contributions/2026-12-09_altermagnet_majorana_gap/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-21696` | **Verifier SHA-256:** `7c5f13992eed580ea3e9fffb28f4c2e8f32eae5638102030e16323d2a9468f0a`
- **Verification:** **CLEAN PASS** — `python -W error verify_altermagnet_majorana_gap.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AltermagnetMajoranaGap.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q BdG altermagnet-SC Hamiltonians confirming topological spectral gap floor and gapless delta=0 edge condition
- Formalized 20 Init-only Lean 4.36.0 theorems including bdgEnergySq_ge_deltaSq, bdgEnergySq_zero_implies_gapless, and altAnisoSq_unit_circle (ALL_ZERO_BAD)
