# Sweep #23190 — Make Each Mistake Only Once: Certified Lifting of Reasoning Nogoods across Problems (`arXiv:2612.10620`, Cycle #2514)

- **Date:** 2026-12-09
- **Paper:** *Make Each Mistake Only Once: Certified Lifting of Reasoning Nogoods across Problems*, `arXiv:2612.10620` (`Automated Reasoning, Certified Stencil Nogoods & Antichain Subsumption (cs.CL)`)
- **Contribution:** [#21019 — `contributions/2026-12-09_certified_nogood_antichain/NOTE.md`](../contributions/2026-12-09_certified_nogood_antichain/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22716` | **Verifier SHA-256:** `d2b75907f287ce6a56e981018d2499ac61acfbe512cf8444d3119e607be4eee9`
- **Verification:** **CLEAN PASS** — `python -W error verify_certified_nogood_antichain.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CertifiedNogoodAntichain.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q antichain subsumption merge reduction, finite-assignment soundness, and search speedup ratio checks
- Formalized 20 Init-only Lean 4.36.0 theorems including antichain_merge_shrinks, exact_match_side_cond, and pruned_gain_monotone (ALL_ZERO_BAD)
