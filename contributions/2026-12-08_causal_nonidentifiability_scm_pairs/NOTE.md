# Proving Nonidentifiability in Causal Inference and Missing Data Problems by Extending Elementary Constructions (`arXiv:2612.11242`)

- **Cycle:** `#1974` | **Contrib:** `#18485` | **Sweep:** `#19981`
- **Opportunity ID:** `OPP-2026-12-08-20011`
- **Domain:** `Machine Learning & Causal Identifiability (stat.ML)`
- **Python Verifier (`-W error`):** [`verify_causal_nonidentifiability_scm_pairs.py`](./verify_causal_nonidentifiability_scm_pairs.py) — `CHECKS=30`, `OVERALL: ALL PASS`, `CERT_SHA256=f4554abb872a794109096950c2edcb4b57d8520fd7a9bcc23a56181193e11168`
- **Lean 4.36.0 Module:** [`lean/CausalNonidentifiabilityScmPairs.lean`](./lean/CausalNonidentifiabilityScmPairs.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs positive structural causal model pairs (M_1, M_2) matching joint observational distributions while separating do-interventions under DAG extensions.

- Verified 30 exact-Q confounded positive SCM pairs agreeing identically on P(B, A, Z) while separating P(A | do(B))
- Formalized 20 Init-only Lean 4.36.0 theorems including obsMixture_invariant_balanced_shift, obsMixture_strict_shift_do, and probComplement_involution (ALL_ZERO_BAD)
