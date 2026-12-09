# Néel-vector control of Majorana edge modes and transport in altermagnet-superconductor hybrids (`arXiv:2612.11006`)

- **Cycle:** `#2324` | **Contrib:** `#19670` | **Sweep:** `#21666`
- **Opportunity ID:** `OPP-2026-12-09-21696`
- **Domain:** `Altermagnet-Superconductor Hybrids & Majorana Modes (cond-mat.mes-hall, cond-mat.supr-con)`
- **Python Verifier (`-W error`):** [`verify_altermagnet_majorana_gap.py`](./verify_altermagnet_majorana_gap.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7c5f13992eed580ea3e9fffb28f4c2e8f32eae5638102030e16323d2a9468f0a`
- **Lean 4.36.0 Module:** [`lean/AltermagnetMajoranaGap.lean`](./lean/AltermagnetMajoranaGap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies BdG Dirac quasiparticle gap floor E^2 = eps^2 + alt^2 + delta^2 >= delta^2 and Neel-angle Pauli anisotropy norm invariance.

- Verified 3 exact-Q BdG altermagnet-SC Hamiltonians confirming topological spectral gap floor and gapless delta=0 edge condition
- Formalized 20 Init-only Lean 4.36.0 theorems including bdgEnergySq_ge_deltaSq, bdgEnergySq_zero_implies_gapless, and altAnisoSq_unit_circle (ALL_ZERO_BAD)
