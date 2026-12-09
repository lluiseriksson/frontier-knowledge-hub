# Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems (`arXiv:2612.10746`)

- **Cycle:** `#2447` | **Contrib:** `#20573` | **Sweep:** `#22679`
- **Opportunity ID:** `OPP-2026-12-09-22269`
- **Domain:** `Decentralized Multi-Agent Abstention Attribution (cs.MA, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_decentralized_abstention_bayes.py`](./verify_decentralized_abstention_bayes.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fe96c61ece4bd3a06ef6d6b06bd5f3605a2fb4fefa4a63d123fbbbd93517d83e`
- **Lean 4.36.0 Module:** [`lean/DecentralizedAbstentionBayes.lean`](./lean/DecentralizedAbstentionBayes.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact Bayesian posterior odds shift pi - rho = rho*(1 - rho)*(L1 - L0)/den and noisy report separation 1 - eta1 - eta0 > 0.

- Verified 3 exact-Q Bayes posterior odds update, noisy report channel separation, and VOI invite gain checks
- Formalized 20 Init-only Lean 4.36.0 theorems including post_shift_identity, post_shift_pos, and rep_gap_antitone (ALL_ZERO_BAD)
