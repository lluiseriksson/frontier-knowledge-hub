# Sharp mediation analysis with recanting witnesses (`arXiv:2612.15458`)

- **Cycle:** `#3387` | **Contrib:** `#26757` | **Sweep:** `#29848`
- **Opportunity ID:** `OPP-2026-12-10-29753`
- **Domain:** `Methodology (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_recanting_witness_mediation.py`](./verify_recanting_witness_mediation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d16357d877849b6147c6205e5ebcd51b83471a005cf4b6e9f734154fe0184046`
- **Lean 4.36.0 Module:** [`RecantingWitnessMediation.lean`](./RecantingWitnessMediation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies telescoping natural path-specific effect sum chi_{P_1}+chi_{P_2}+chi_{P_3} = E[Y(1)] - E[Y(0)] on exact NPSEM-IE specification (eq [2],[5],[6]), and sharp Frechet-Hoeffding coupling bounds [0, 3/10] (prop:population_bounds).

- Verified 3 exact-Q causal mediation suites confirming NPSEM-IE path effect telescoping and sharp Frechet-Hoeffding optimal-transport interval bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including mediation_telescoping_decomposition, frechet_hoeffding_coupling_upper, and entropic_ot_regularization_gap (ALL_ZERO_BAD)
