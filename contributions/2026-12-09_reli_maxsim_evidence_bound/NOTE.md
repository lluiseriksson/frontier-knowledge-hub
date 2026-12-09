# Efficient yet Effective: Visual Document Retrieval via Plug-and-Play Reconstructive Late Interaction (`arXiv:2612.10866`)

- **Cycle:** `#2381` | **Contrib:** `#20117` | **Sweep:** `#22168`
- **Opportunity ID:** `OPP-2026-12-09-22198`
- **Domain:** `Reconstructive Late-Interaction Visual Document Retrieval (cs.IR)`
- **Python Verifier (`-W error`):** [`verify_reli_maxsim_evidence_bound.py`](./verify_reli_maxsim_evidence_bound.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ab9573e24d4e442a4e6483ed1b28aa5ca53910193ea9679b5e5eb18548df4980`
- **Lean 4.36.0 Module:** [`lean/ReliMaxSimEvidenceBound.lean`](./lean/ReliMaxSimEvidenceBound.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ColPali/ReLI MaxSim late-interaction top-K evidence dominance, diagonal lower bounds, and max(window, response) score fusion.

- Verified 3 exact-Q MaxSim similarity dominance, reconstructive window fusion, and top-patch selection checks
- Formalized 20 Init-only Lean 4.36.0 theorems including maxSim2_le_top, maxSim2_mono, and fuseEv_ge_win (ALL_ZERO_BAD)
