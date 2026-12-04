# An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability in Web-Search-Enabled LLM APIs: Constructive Lean 4 Universal fan-out observability equivalence proving complete external observability (`fObs = fObs + fHid`) holds IFF hidden derived queries vanish (`fHid = 0`)

- **Original Paper:** Kizzy Terra, Diogo Cortiz, [arXiv:2612.03698](https://arxiv.org/abs/2612.03698)
- **Date (UTC):** 2026-12-04T02:34:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`19947f074582ded5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_query_fanout_audit.py`](src/verify_query_fanout_audit.py), [`lean/QueryFanoutAudit.lean`](lean/QueryFanoutAudit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kizzy Terra, Diogo Cortiz ([arXiv:2612.03698](https://arxiv.org/abs/2612.03698), *An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability in Web-Search-Enabled LLM APIs*) study An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability in Web-Search-Enabled LLM APIs.

## Our Verified Contribution

1. **Universal fan-out observability equivalence proving complete external observability (`fObs = fObs + fHid`) holds IFF hidden derived queries vanish (`fHid = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Web-Search LLM Query Fan-Out External Observability Gap Bound) (Python `0/0/0`, `19947f074582ded5`):** exact-Q/integer verification.
