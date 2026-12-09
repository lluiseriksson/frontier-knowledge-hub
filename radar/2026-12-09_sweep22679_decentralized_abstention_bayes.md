# Sweep #22679 — Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems (`arXiv:2612.10746`, Cycle #2447)

- **Date:** 2026-12-09
- **Paper:** *Can't Be Done or Can't Do? Attributing Abstention in Decentralized Heterogeneous Multi-Agent Systems*, `arXiv:2612.10746` (`Decentralized Multi-Agent Abstention Attribution (cs.MA, cs.AI)`)
- **Contribution:** [#20573 — `contributions/2026-12-09_decentralized_abstention_bayes/NOTE.md`](../contributions/2026-12-09_decentralized_abstention_bayes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22269` | **Verifier SHA-256:** `fe96c61ece4bd3a06ef6d6b06bd5f3605a2fb4fefa4a63d123fbbbd93517d83e`
- **Verification:** **CLEAN PASS** — `python -W error verify_decentralized_abstention_bayes.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DecentralizedAbstentionBayes.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Bayes posterior odds update, noisy report channel separation, and VOI invite gain checks
- Formalized 20 Init-only Lean 4.36.0 theorems including post_shift_identity, post_shift_pos, and rep_gap_antitone (ALL_ZERO_BAD)
