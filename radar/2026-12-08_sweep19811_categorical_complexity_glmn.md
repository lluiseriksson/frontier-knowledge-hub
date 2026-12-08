# Sweep #19811 — Categorical Complexity of Verma and Simple Modules in Category O for gl(m|n) (`arXiv:2612.11505`, Cycle #1804)

- **Date:** 2026-12-08
- **Paper:** *Categorical Complexity of Verma and Simple Modules in Category O for gl(m|n)*, `arXiv:2612.11505` (`Representation Theory of Lie Superalgebras (math.RT)`)
- **Contribution:** [#18315 — `contributions/2026-12-08_categorical_complexity_glmn/NOTE.md`](../contributions/2026-12-08_categorical_complexity_glmn/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19841` | **Verifier SHA-256:** `263640075710d366ed5e1cb04eeeaeedf19687110cc39497da39a803ad9d01a7`
- **Verification:** **CLEAN PASS** — `python -W error verify_categorical_complexity_glmn.py` -> `CHECKS=155`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CategoricalComplexityGlmn.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified Verma/simple complexity laws, Ext^j polynomial growth degrees k-1, Weyl orders m!n!, 2^{mn} exterior weights, and twisting column bounds |W|D+1 across atypicalities
- Formalized 20 Init-only Lean 4.36.0 theorems for simple-doubles-Verma complexity, commutative atypicality caps min(m,n), and BGG depth-Weyl monotonicity (ALL_ZERO_BAD)
