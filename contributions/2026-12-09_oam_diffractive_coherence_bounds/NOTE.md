# Robust orbital angular momentum-multiplexed diffractive inference under partial coherence (`arXiv:2612.11110`)

- **Cycle:** `#2281` | **Contrib:** `#19627` | **Sweep:** `#21623`
- **Opportunity ID:** `OPP-2026-12-09-21653`
- **Domain:** `OAM Diffractive Optics & Partial Coherence (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_oam_diffractive_coherence_bounds.py`](./verify_oam_diffractive_coherence_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c8a3f6bc3348808005c5bcc836c50b5a15a995e62286bea79ef295ceff6e5898`
- **Lean 4.36.0 Module:** [`lean/OamDiffractiveCoherenceBounds.lean`](./lean/OamDiffractiveCoherenceBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies partial-coherence ensemble intensity gap 2*(x^2 + y^2) - (x + y)^2 = (x - y)^2 >= 0 and exact multi-mode ensemble fluctuation energy split.

- Verified 3 exact-Q OAM ensemble average-power minus coherent-power variance decompositions
- Formalized 20 Init-only Lean 4.36.0 theorems including coh_plus_diff_eq_ens, varGap2_eq_diff_sq, and cohPower2_le_ensPower2 (ALL_ZERO_BAD)
