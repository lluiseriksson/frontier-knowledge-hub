# A Bayesian Approach to Prioritizing the Follow-Up of Near-Earth Objects: Constructive Lean 4 Universal NEO Triage Partition proving partitioning `tot` newly discovered NEO candidates into high-value immediate follow-up `1 <= nPri` and deferred queue `nDef` (`nPri + nDef = tot`) satisfies `nDef < tot` and `tot - nPri = nDef`.

- **Original Paper:** Devanshi Singh, Mario Jurić, Željko Ivezić, [arXiv:2611.34790](https://arxiv.org/abs/2611.34790)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`62016c8040d2fc81`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neo_bayes_fup.py`](src/verify_neo_bayes_fup.py), [`lean/NeoBayesFup.lean`](lean/NeoBayesFup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Devanshi Singh, Mario Jurić, Željko Ivezić ([arXiv:2611.34790](https://arxiv.org/abs/2611.34790), *A Bayesian Approach to Prioritizing the Follow-Up of Near-Earth Objects*) study A Bayesian Approach to Prioritizing the Follow-Up of Near-Earth Objects.

## Our Verified Contribution

1. **Universal NEO Triage Partition proving partitioning `tot` newly discovered NEO candidates into high-value immediate follow-up `1 <= nPri` and deferred queue `nDef` (`nPri + nDef = tot`) satisfies `nDef < tot` and `tot - nPri = nDef`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bayesian Near-Earth-Object Follow-Up Scheduling Priority Partition) (Python `0/0/0`, `62016c8040d2fc81`):** exact-Q/integer verification.
