# When Evidence Metrics Disagree? Controlled Evaluation of Budgeted Multi-Hop Question Answering (`arXiv:2612.09880`)

- **Cycle:** `#2796` | **Contrib:** `#23186` | **Sweep:** `#25697`
- **Opportunity ID:** `OPP-2026-12-09-25602`
- **Domain:** `Combinatorial Probability & Evaluation Theory, Budgeted Multi-Hop Evidence (cs.CL, cs.AI)`
- **Python Verifier (`-W error`):** [`verify_budgeted_oracle.py`](./verify_budgeted_oracle.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=986562cbaf0e7131841108b13cf6acbcd8e2ae5d40eba5ba372e1262db4e3b2c`
- **Lean 4.36.0 Module:** [`lean/BudgetedEvidenceOracle.lean`](./lean/BudgetedEvidenceOracle.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 27 hockey-stick oracle probability normalizations (E[O_3]=49/75), hypergeometric CDFs [1/60, 3/20, 3/5, 1], and nested chain bounds.

- Verified 3 exact-Q suites covering 27 (m,k) hockey-stick oracle normalizations, product hypergeometric CDFs [1/60..1], and nested trace chain bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including comb2_step_exact, nested_chain_s_le_g, and proxyGap_antitone_chosen (ALL_ZERO_BAD)
