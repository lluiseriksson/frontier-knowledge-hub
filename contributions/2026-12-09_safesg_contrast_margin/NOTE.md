# SafeSG: Detect Late, Repair Early with Scene Graphs for Safer Next-Scale Autoregressive Image Generation (`arXiv:2612.10820`)

- **Cycle:** `#2405` | **Contrib:** `#20531` | **Sweep:** `#22637`
- **Opportunity ID:** `OPP-2026-12-09-22227`
- **Domain:** `Safe Scene-Graph Autoregressive Image Generation (cs.CV, cs.AI, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_safesg_contrast_margin.py`](./verify_safesg_contrast_margin.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=92520ad04ba34c970342e90daba7eb3ba3e2269958e26d01331a8f6e588563b9`
- **Lean 4.36.0 Module:** [`lean/SafeSgContrastMargin.lean`](./lean/SafeSgContrastMargin.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dual-view cosine contrast gap safety margins, antisymmetric harmful/benign reflection, and temperature scaling monotonicity.

- Verified 3 exact-Q dual-view safety margin, early repair risk inversion, and temperature scaling monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including viewScore2_pos, avgBound2_symm_complement, and repairDrop_add (ALL_ZERO_BAD)
