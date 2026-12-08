# Action Decision Models for Computer Use (`arXiv:2612.11711`)

- **Cycle:** `#2029` | **Contrib:** `#18540` | **Sweep:** `#20036`
- **Opportunity ID:** `OPP-2026-12-08-20066`
- **Domain:** `Computer-Use Agents & Equivalence-Class RL Baselines (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_adm_equivalent_action_baseline.py`](./verify_adm_equivalent_action_baseline.py) — `CHECKS=56`, `OVERALL: ALL PASS`, `CERT_SHA256=70c791579e55b2ff9aeef3c0c8ff51be070262b94c8370ebe17787e8604b7223`
- **Lean 4.36.0 Module:** [`lean/AdmEquivalentActionBaseline.lean`](./lean/AdmEquivalentActionBaseline.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies uniform equivalent-action soft targets on simplex Delta^{K-1}, unbiased zero-mean RLOO/equivalence baselines b_t^{eq} = 1[c~c'] - M_t/K, and normalized weights.

- Verified 56 exact-Q simplex soft targets, zero-mean equivalence-class advantage expectations across K <= 12, and L-normalized batch weights
- Formalized 20 Init-only Lean 4.36.0 theorems including uniform_equiv_sum_zero, eqBaselineScaled_equiv, and baseline_shift_cancel (ALL_ZERO_BAD)
