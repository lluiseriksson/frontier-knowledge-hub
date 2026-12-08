# Categorical Complexity of Verma and Simple Modules in Category O for gl(m|n) (`arXiv:2612.11505`)

- **Cycle:** `#1804` | **Contrib:** `#18315` | **Sweep:** `#19811`
- **Opportunity ID:** `OPP-2026-12-08-19841`
- **Domain:** `Representation Theory of Lie Superalgebras (math.RT)`
- **Python Verifier (`-W error`):** [`verify_categorical_complexity_glmn.py`](./verify_categorical_complexity_glmn.py) — `CHECKS=155`, `OVERALL: ALL PASS`, `CERT_SHA256=263640075710d366ed5e1cb04eeeaeedf19687110cc39497da39a803ad9d01a7`
- **Lean 4.36.0 Module:** [`lean/CategoricalComplexityGlmn.lean`](./lean/CategoricalComplexityGlmn.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Determines exact categorical complexity c_O(M)=k, c_O(L)=2k, and c_n(L)=k for gl(m|n) modules of atypicality k alongside 2^{mn} exterior weights and |W|D+1 BGG bounds.

- Verified Verma/simple complexity laws, Ext^j polynomial growth degrees k-1, Weyl orders m!n!, 2^{mn} exterior weights, and twisting column bounds |W|D+1 across atypicalities
- Formalized 20 Init-only Lean 4.36.0 theorems for simple-doubles-Verma complexity, commutative atypicality caps min(m,n), and BGG depth-Weyl monotonicity (ALL_ZERO_BAD)
