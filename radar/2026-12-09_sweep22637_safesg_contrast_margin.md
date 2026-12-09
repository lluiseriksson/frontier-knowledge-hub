# Sweep #22637 — SafeSG: Detect Late, Repair Early with Scene Graphs for Safer Next-Scale Autoregressive Image Generation (`arXiv:2612.10820`, Cycle #2405)

- **Date:** 2026-12-09
- **Paper:** *SafeSG: Detect Late, Repair Early with Scene Graphs for Safer Next-Scale Autoregressive Image Generation*, `arXiv:2612.10820` (`Safe Scene-Graph Autoregressive Image Generation (cs.CV, cs.AI, cs.LG)`)
- **Contribution:** [#20531 — `contributions/2026-12-09_safesg_contrast_margin/NOTE.md`](../contributions/2026-12-09_safesg_contrast_margin/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22227` | **Verifier SHA-256:** `92520ad04ba34c970342e90daba7eb3ba3e2269958e26d01331a8f6e588563b9`
- **Verification:** **CLEAN PASS** — `python -W error verify_safesg_contrast_margin.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SafeSgContrastMargin.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dual-view safety margin, early repair risk inversion, and temperature scaling monotonicity checks
- Formalized 20 Init-only Lean 4.36.0 theorems including viewScore2_pos, avgBound2_symm_complement, and repairDrop_add (ALL_ZERO_BAD)
