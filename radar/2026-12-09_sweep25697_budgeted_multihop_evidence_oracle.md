# Sweep #25697 — When Evidence Metrics Disagree? Controlled Evaluation of Budgeted Multi-Hop Question Answering (`arXiv:2612.09880`, Cycle #2796)

- **Date:** 2026-12-09
- **Paper:** *When Evidence Metrics Disagree? Controlled Evaluation of Budgeted Multi-Hop Question Answering*, `arXiv:2612.09880` (`Combinatorial Probability & Evaluation Theory, Budgeted Multi-Hop Evidence (cs.CL, cs.AI)`)
- **Contribution:** [#23186 — `contributions/2026-12-09_budgeted_multihop_evidence_oracle/NOTE.md`](../contributions/2026-12-09_budgeted_multihop_evidence_oracle/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25602` | **Verifier SHA-256:** `986562cbaf0e7131841108b13cf6acbcd8e2ae5d40eba5ba372e1262db4e3b2c`
- **Verification:** **CLEAN PASS** — `python -W error verify_budgeted_oracle.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BudgetedEvidenceOracle.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 27 (m,k) hockey-stick oracle normalizations, product hypergeometric CDFs [1/60..1], and nested trace chain bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including comb2_step_exact, nested_chain_s_le_g, and proxyGap_antitone_chosen (ALL_ZERO_BAD)
