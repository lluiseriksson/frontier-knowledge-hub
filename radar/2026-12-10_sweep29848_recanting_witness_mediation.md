# Sweep #29848 — Sharp mediation analysis with recanting witnesses (`arXiv:2612.15458`, Cycle #3387)

- **Date:** 2026-12-10
- **Paper:** *Sharp mediation analysis with recanting witnesses*, `arXiv:2612.15458` (`Methodology (stat.ME)`)
- **Contribution:** [#26757 — `contributions/2026-12-10_recanting_witness_mediation/NOTE.md`](../contributions/2026-12-10_recanting_witness_mediation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29753` | **Verifier SHA-256:** `d16357d877849b6147c6205e5ebcd51b83471a005cf4b6e9f734154fe0184046`
- **Verification:** **CLEAN PASS** — `python -W error verify_recanting_witness_mediation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true RecantingWitnessMediation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q causal mediation suites confirming NPSEM-IE path effect telescoping and sharp Frechet-Hoeffding optimal-transport interval bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mediation_telescoping_decomposition, frechet_hoeffding_coupling_upper, and entropic_ot_regularization_gap (ALL_ZERO_BAD)
